# Render and deliver a video

Use a connected video tool when it accepts a source photo and can deliver the requested picture and sound. Pass the original attachment in its first-frame field, send the shot plan as its input, and check that the finished result is available for playback. If the tool exposes a shot array, use it to express the timing directly. Preview the actual cut and listen when the host supplies playback.

## Optional public fal runner

The [runner](../scripts/render_fal.py) uses the [Kling 3.0 Standard image-to-video model on fal](https://fal.ai/models/fal-ai/kling-video/v3/standard/image-to-video/api). It submits the first frame and multiple timed shots in one request and supports native audio. The input photo determines the model's aspect ratio. Use a connected model with ratio controls if an exact output ratio needs to differ from the photo, or make an explicitly agreed fit of the input frame before submitting.

This route requires Python 3.9+, `ffprobe` from FFmpeg, network access to fal and its video storage, and a configured `FAL_KEY`. Keep the key in the host or shell's secret environment, and enable the automatic fallback by setting `PHOTO_TO_VLOG_BACKEND=fal` in the runtime. The fallback submits the attached photo and shot directions to fal and uses the user's fal credits. Invoke it when that fallback was enabled by the user or when the user explicitly chooses fal for the current video. Never copy the key into chat, the plan, or the repository.

### Input and launch

Write a private JSON plan with the following shape. Choose a total duration from 5 to 8 seconds, with 6 seconds as the default. Use integer seconds for the 3–4 shots, and include continuity anchors and the applicable audio direction in the shot text. The running times start at zero and follow from the individual shot lengths.

```json
{
  "duration_seconds": 6,
  "audio": "music",
  "shots": [
    {"duration_seconds": 2, "prompt": "Open on the uploaded frame. The orange tabby with a white bib flicks an ear. Start a sparse felt-piano bed and a low linen rustle."},
    {"duration_seconds": 2, "prompt": "Low close-up of the same tabby's striped paw stepping into the warm sun patch. Keep the piano low and emphasize the soft paw contact."},
    {"duration_seconds": 2, "prompt": "Return to the bright side of the tabby's white bib and relaxed face for a slow blink. Let the piano resolve into quiet room tone."}
  ]
}
```

Use `music` for an instrumental bed and scene sounds, `ambient` for scene sounds only, or `mute` for silence. For ambient-only sound, direct the model to use location sounds and omit music in the relevant shot prompts. For mute, the runner disables native audio. Use a readable JPEG, PNG, or WebP. If the source format needs conversion, preserve orientation and composition.

Run the command from the skill directory, replacing the example paths with the actual attachment, scratch paths, and final output. Keep the receipt and plan out of the public deliverables. Choose new paths for each independently requested generation.

```sh
python3 scripts/render_fal.py --job work/vlog-job.json --output outputs/photo-vlog.mp4 \
  start --image work/source.jpg --plan work/vlog-plan.json
```

Wait for the same job until it finishes. The runner downloads the MP4, verifies its video stream, duration within 0.2 seconds of the request, and whether an audio stream is present as expected. It publishes the file only after those checks. Playback review is needed to assess first-frame fidelity, visible shot changes, and music or sound quality.

### Resume a submitted job

Keep the receipt and resume with the same command paths if polling or download is interrupted. Resuming issues no new generation request. If the receipt records an unknown submission outcome, check the provider's request history before another submission.

```sh
python3 scripts/render_fal.py --job work/vlog-job.json --output outputs/photo-vlog.mp4 resume
```

See the [fal queue protocol](https://fal.ai/docs/documentation/model-apis/inference/queue) and [model pricing](https://fal.ai/models/fal-ai/kling-video/v3/standard/image-to-video).
