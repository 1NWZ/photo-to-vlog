import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import render_fal


class RenderTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.image = self.directory / "reference.png"
        self.image.write_bytes(b"fake image passed through to the mock API")
        self.receipt = self.directory / "job.json"
        self.output = self.directory / "vlog.mp4"
        self.plan = {
            "duration_seconds": 8,
            "audio": "music",
            "shots": [
                {"duration_seconds": 2, "prompt": "Open on the reference."},
                {"duration_seconds": 3, "prompt": "Follow the gesture."},
                {"duration_seconds": 3, "prompt": "Hold the payoff."},
            ],
        }
        self.job = {
            "request_id": "test-job",
            "status_url": "https://queue.fal.run/fal-ai/kling-video/requests/test-job/status",
            "response_url": "https://queue.fal.run/fal-ai/kling-video/requests/test-job",
        }
        self.result = {"video": {"url": "https://v3b.fal.media/files/vlog.mp4"}}

    def probe_output(self, include_audio=True):
        streams = [{"codec_type": "video"}]
        if include_audio:
            streams.append({"codec_type": "audio"})
        info = {"format": {"format_name": "mov,mp4", "duration": "8.01"}, "streams": streams}
        return subprocess.CompletedProcess([], 0, json.dumps(info), "")

    def test_complete_render_and_resume(self):
        response = lambda item: io.BytesIO(json.dumps(item).encode())
        with patch.object(render_fal.HTTP, "open", side_effect=[
            response(self.job), response({"status": "IN_PROGRESS"}), response({"status": "COMPLETED"}),
            response(self.result), io.BytesIO(b"fixture MP4 verified by mocked ffprobe"),
        ]) as http, patch.object(render_fal.time, "sleep"), patch.object(
            render_fal.subprocess, "run", return_value=self.probe_output()
        ):
            render_fal.start_job(self.image, self.plan, self.receipt, "test-key")
            job = render_fal.read_object(self.receipt)
            result = render_fal.wait_for_result(job, "test-key", timeout=60)
            seconds = render_fal.save_video(result, job, self.output, "ffprobe")

        self.assertAlmostEqual(seconds, 8.01)
        self.assertTrue(self.output.is_file())
        requests = [entry.args[0] for entry in http.call_args_list]
        self.assertEqual([request.get_method() for request in requests], ["POST", "GET", "GET", "GET", "GET"])
        payload = json.loads(requests[0].data)
        self.assertTrue(payload["start_image_url"].startswith("data:image/png;base64,"))
        self.assertTrue(payload["generate_audio"])
        self.assertEqual([shot["duration"] for shot in payload["multi_prompt"]], ["2", "3", "3"])
        self.assertIsNone(requests[-1].get_header("Authorization"))

    def test_mismatched_plan_does_not_submit(self):
        self.plan["duration_seconds"] = 7
        with patch.object(render_fal, "queue_json") as queue, self.assertRaisesRegex(ValueError, "add up"):
            render_fal.start_job(self.image, self.plan, self.receipt, "test-key")
        queue.assert_not_called()
        self.assertFalse(self.receipt.exists())

    def test_valid_five_to_eight_second_plans(self):
        for seconds in range(5, 9):
            with self.subTest(seconds=seconds):
                self.plan["duration_seconds"] = seconds
                self.plan["shots"][-1]["duration_seconds"] = seconds - 4
                self.plan["shots"][1]["duration_seconds"] = 2
                payload = render_fal.build_payload(self.image, self.plan)
                self.assertEqual(payload["duration"], str(seconds))

    def test_rejects_duration_outside_new_range(self):
        for seconds in (4, 9):
            with self.subTest(seconds=seconds), self.assertRaisesRegex(ValueError, "5 to 8"):
                self.plan["duration_seconds"] = seconds
                render_fal.build_payload(self.image, self.plan)

    def test_interrupted_submission_refuses_to_submit_again(self):
        with patch.object(render_fal, "queue_json", side_effect=TimeoutError) as queue:
            with self.assertRaises(TimeoutError):
                render_fal.start_job(self.image, self.plan, self.receipt, "test-key")
            with self.assertRaises(FileExistsError):
                render_fal.start_job(self.image, self.plan, self.receipt, "test-key")
            with self.assertRaisesRegex(ValueError, "outcome is unknown"):
                render_fal.wait_for_result(render_fal.read_object(self.receipt), "test-key", timeout=60)
        queue.assert_called_once()

    def test_required_audio_missing_leaves_no_final_or_partial_file(self):
        job = dict(self.job, duration_seconds=8, audio="music")
        with patch.object(render_fal.HTTP, "open", return_value=io.BytesIO(b"fake video")), patch.object(
            render_fal.subprocess, "run", return_value=self.probe_output(include_audio=False)
        ), self.assertRaisesRegex(ValueError, "audio track"):
            render_fal.save_video(self.result, job, self.output, "ffprobe")
        self.assertFalse(self.output.exists())
        self.assertEqual(list(self.directory.glob("*.mp4")), [])
