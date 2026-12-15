#!/usr/bin/env python3
"""Render and verify one photo-to-vlog MP4 using fal's public queue API."""

import argparse
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

QUEUE_URL = "https://queue.fal.run/fal-ai/kling-video/v3/standard/image-to-video"
IMAGE_TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, new_url):
        return None


HTTP = build_opener(NoRedirect())


def read_object(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} must contain a JSON object.")
    return data


def queue_json(url, key, payload=None):
    if not isinstance(url, str) or urlsplit(url).scheme != "https" or urlsplit(url).netloc != "queue.fal.run":
        raise ValueError("Received an invalid fal queue URL.")
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload is not None else None
    headers = {"Authorization": f"Key {key}", "Content-Type": "application/json"}
    try:
        with HTTP.open(Request(url, data=body, headers=headers), timeout=45) as response:
            data = json.load(response)
    except HTTPError as exc:
        raise ValueError(f"The fal queue returned HTTP {exc.code}.") from exc
    if not isinstance(data, dict):
        raise ValueError("Received an unexpected fal queue response.")
    return data


def build_payload(image, plan):
    seconds = plan.get("duration_seconds")
    shots = plan.get("shots")
    audio = plan.get("audio")
    if type(seconds) is not int or not 8 <= seconds <= 15:
        raise ValueError("duration_seconds must be an integer from 8 to 15.")
    if audio not in ("music", "ambient", "mute"):
        raise ValueError("audio must be music, ambient, or mute.")
    if not isinstance(shots, list) or not 3 <= len(shots) <= 6:
        raise ValueError("The render plan must contain 3–6 shots.")

    multi_prompt = []
    for shot in shots:
        if not isinstance(shot, dict):
            raise ValueError("Each shot must be an object.")
        duration = shot.get("duration_seconds")
        prompt = shot.get("prompt")
        if type(duration) is not int or duration < 1 or not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Each shot needs a positive whole-second duration and prompt.")
        multi_prompt.append({"duration": str(duration), "prompt": prompt.strip()})
    if sum(int(shot["duration"]) for shot in multi_prompt) != seconds:
        raise ValueError("Shot durations must add up to duration_seconds.")

    mime = IMAGE_TYPES.get(image.suffix.lower())
    if not mime:
        raise ValueError("Supply a readable JPEG, PNG, or WebP first frame.")
    photo = image.read_bytes()
    if not photo:
        raise ValueError("The first-frame image is empty.")
    encoded = base64.b64encode(photo).decode("ascii")
    return {
        "start_image_url": f"data:{mime};base64,{encoded}",
        "duration": str(seconds),
        "generate_audio": audio != "mute",
        "shot_type": "customize",
        "multi_prompt": multi_prompt,
    }


def start_job(image, plan, receipt, key):
    payload = build_payload(image, plan)
    receipt.parent.mkdir(parents=True, exist_ok=True)
    # Reserve the receipt before the billable POST so concurrent or interrupted runs
    # cannot automatically submit a second job at the same path.
    with receipt.open("x", encoding="utf-8") as handle:
        json.dump({"state": "submitting"}, handle)
    queued = queue_json(QUEUE_URL, key, payload)
    fields = ("request_id", "status_url", "response_url")
    if any(not isinstance(queued.get(field), str) or not queued[field] for field in fields):
        raise ValueError("The submission response did not include a complete job receipt.")
    job = {field: queued[field] for field in fields}
    job.update(duration_seconds=plan["duration_seconds"], audio=plan["audio"])

    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=receipt.parent, delete=False) as handle:
        temp = Path(handle.name)
        json.dump(job, handle)
    try:
        temp.replace(receipt)
    finally:
        temp.unlink(missing_ok=True)
    return job


def wait_for_result(job, key, timeout):
    if job.get("state") == "submitting":
        raise ValueError("Submission outcome is unknown. Check fal request history before starting another job.")
    if not all(job.get(field) for field in ("request_id", "status_url", "response_url")):
        raise ValueError("The receipt is missing queue information.")
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        state = queue_json(job["status_url"], key).get("status")
        if state == "COMPLETED":
            return queue_json(job["response_url"], key)
        if state not in ("IN_QUEUE", "IN_PROGRESS"):
            raise ValueError("Unexpected queue status. Consult the existing job in fal.")
        time.sleep(min(5, max(0, deadline - time.monotonic())))
    raise ValueError("The job is still running. Resume with the same receipt to continue waiting.")


def verify_mp4(probe, path, expected_seconds, audio):
    args = [probe, "-v", "error", "-show_entries", "stream=codec_type:format=format_name,duration",
            "-of", "json", str(path)]
    result = subprocess.run(args, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        raise ValueError("The downloaded result is not a readable video file.")
    metadata = json.loads(result.stdout)
    streams = {item["codec_type"] for item in metadata.get("streams", [])}
    container = metadata.get("format", {})
    if "mp4" not in container.get("format_name", "").split(",") or "video" not in streams:
        raise ValueError("The result does not contain an MP4 video stream.")
    seconds = float(container.get("duration") or 0)
    if not expected_seconds - 0.2 <= seconds <= expected_seconds + 0.2:
        raise ValueError(f"The returned video duration is {seconds:.2f}s. Expected {expected_seconds}s.")
    if ("audio" in streams) != (audio != "mute"):
        raise ValueError("The returned video does not have the requested audio track configuration.")
    return seconds


def save_video(result, job, output, probe):
    video = result.get("video")
    url = video.get("url") if isinstance(video, dict) else None
    if not isinstance(url, str):
        raise ValueError("The model did not return a video URL.")
    location = urlsplit(url)
    host = location.hostname or ""
    if location.scheme != "https" or location.netloc != host or not (
        host == "storage.googleapis.com" or host == "fal.media" or host.endswith(".fal.media")
    ):
        raise ValueError("The model returned a video outside its documented storage hosts.")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".mp4", delete=False) as handle:
        temp = Path(handle.name)
    try:
        with HTTP.open(Request(url), timeout=90) as source, temp.open("wb") as target:
            shutil.copyfileobj(source, target)
        seconds = verify_mp4(probe, temp, job["duration_seconds"], job["audio"])
        # Publish atomically without replacing any existing result.
        os.link(temp, output)
    finally:
        temp.unlink(missing_ok=True)
    return seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job", required=True, type=Path, help="Private queue receipt path")
    parser.add_argument("--output", required=True, type=Path, help="New MP4 file to create")
    parser.add_argument("--timeout", type=int, default=1200, help="Seconds to wait for the existing job")
    commands = parser.add_subparsers(dest="command", required=True)
    start = commands.add_parser("start", help="Submit one new generation request")
    start.add_argument("--image", required=True, type=Path)
    start.add_argument("--plan", required=True, type=Path)
    commands.add_parser("resume", help="Poll or download an already submitted job")
    args = parser.parse_args()

    try:
        if args.output.suffix.lower() != ".mp4" or args.output.exists() or args.timeout < 1:
            raise ValueError("Use a new .mp4 output path and a positive timeout.")
        if args.job.resolve() == args.output.resolve():
            raise ValueError("The receipt and MP4 output must use different paths.")
        probe = shutil.which("ffprobe")
        if not probe:
            raise ValueError("Install ffprobe from FFmpeg before submitting a render.")
        key = os.environ.get("FAL_KEY")
        if not key:
            raise ValueError("Set FAL_KEY in the runtime before submitting a render.")
        if args.command == "start":
            job = start_job(args.image, read_object(args.plan), args.job, key)
        else:
            job = read_object(args.job)
        result = wait_for_result(job, key, args.timeout)
        seconds = save_video(result, job, args.output, probe)
    except (ValueError, KeyError, OSError, URLError, subprocess.TimeoutExpired) as exc:
        print(f"Render incomplete: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({"video": str(args.output.resolve()), "duration_seconds": seconds, "audio": job["audio"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
