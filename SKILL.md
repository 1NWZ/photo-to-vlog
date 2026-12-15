---
name: photo-to-vlog
description: Generate and deliver a 5–8 second multi-shot vlog video with background music and scene sounds from a single uploaded photo. Use for direct photo-to-video vlog generation (单图 Vlog、照片生成视频、直接出片). Also supports a storyboard or model prompt when explicitly requested.
license: MIT
metadata:
  version: "0.3.0"
---

# Photo to Vlog

When invoked with one readable photo, generate a short vlog and return the finished video. The prompt and storyboard are inputs to generation. Return them as the deliverable only when the user explicitly asks for a prompt, storyboard, or text-only rehearsal. Use the language of the request, or the conversation language for a photo-only invocation.

## 1. Choose the rendering path

- For direct video, select an available, authorized image-to-video tool with a first-frame input and support for the requested duration, multiple shots, and audio. Prefer a single generation with native audio. If the connected provider can produce picture and sound separately, complete the edit and return the muxed video when you have the tools and authorized audio.
- When the host has no suitable connected generator, use the [public fal runner](references/rendering.md) if the user has selected it, or enabled it in this runtime, and its prerequisites are available. That path sends the source photo and shot directions to fal to run Kling and can consume account credits.
- If neither path is ready, state the concrete blocker and ask the user to connect or choose an available renderer. Keep the prompt as an intermediate unless the user explicitly requests it. For a render already in progress, continue polling the existing job. If host limits prevent further polling, report its status and keep the job reference for resumption.

## 2. Anchor the story in the photo

- Identify the main subject, setting, light, and two to four visible details that later shots should preserve. Anchor a person by visible face, hair, clothing, and accessories, an animal by markings and proportions, and an object or scene by its shape, color, and distinctive details. For a group, keep the visible headcount and each person's distinguishing details.
- Attach the uploaded photo as the first frame. Start the opening shot at its original composition and let motion develop from it. Preserve framing by default. When the user requests a different aspect ratio, protect the source composition and account for any fit or crop the renderer will require.
- Treat additions as creative continuation. Use motion, tactile details, and a modest reveal that fit the source. Preserve ambiguous details at the level you can see and leave unseen identities, locations, and backstories unspecified.
- If the photo is missing or unreadable, ask for one readable re-upload. If several photos arrive with no lead specified, use the first readable photo and identify it in one line outside the prompt. If the user explicitly requests a text-only rehearsal, use their description and label it as such.

## 3. Plan one short sequence

- Default to **6 seconds**. Honor requested durations within **5–8 seconds**. If the user asks for a duration outside this range, use the nearest endpoint and mention the adjustment. When a named model offers fixed lengths, use a supported option inside the range if the user allows flexibility. For an exact duration, prefer one longer generation and trim it if supported. Assemble authorized segments when needed. If the host cannot produce the requested duration, report the limitation and ask whether a feasible length works.
- Write **3–4** shots with contiguous timestamps from zero to the duration. Use three shots by default. Use a fourth in a 7–8 second clip when a brief cutaway or change of viewpoint adds something to the story. Give each shot one dominant action and enough screen time to read it.
- Build an opening, a development beat, and a visible ending. Change scale or point of view when the viewer learns something new. Use a close detail, environmental cutaway, or brief POV where it serves the story. Choose cuts, matching action, or lens occlusion based on what moves through the frame. One motivated transition is often enough.
- Keep camera motion coherent with the action. Describe the position and motion without stacking conflicting movements. Match the photo's palette and lighting, then apply any user-directed finish consistently. CCD texture, fisheye, and handheld footage are options driven by the image or brief.

## 4. Render and deliver

Prepare the model input with three parts:

1. Total duration, first-frame instruction, and source-specific continuity anchors.
2. A timed shot list. Each entry names the framing, camera movement or locked position, one readable action, and any relevant cut or transition. End on a deliberate held image, action payoff, or settling motion.
3. Visual treatment and audio direction. Describe an original instrumental bed by mood, instrumentation, and pulse. Cue two or more plausible scene sounds at their corresponding actions or times and keep them intelligible under the music. Use an instrumental closing beat or natural tail when it suits the ending. Honor explicit quiet, no-music, or mute requests.

- Submit the selected photo and the plan to the rendering tool in the same turn. Enable audio for music or ambient sound, and request a mute clip when explicitly asked. A no-music request allows scene sounds. Use the backend's progress tools or resume its existing job after a polling timeout. Check the result before considering another chargeable generation.
- Verify the returned result is a video, check its duration and audio track when the tools support inspection, and check the opening, cuts, and sound balance if playback is available. If audio or another required part is missing, complete it with available editing tools, or state the specific shortfall. Describe only the checks you performed.
- Return the video directly with the host's player or attachment. Prefer a local MP4 when the host can save it. If the tool supplies a hosted video and the host supports no inline playback or local export, use the provider's playable result link. Keep intermediate files and raw prompts out of the default reply.
- In explicit prompt-only mode, return one copy-ready prompt with those three parts and include a short edit note if a named model requires separate sound or assembly.

## References

- Choose a plausible beginning, change and payoff with [storytelling patterns](references/storytelling.md).
- Use the [cinematography guide](references/cinematography.md) to time shots and connect viewpoints.
- Use [visual styles](references/visual-styles.md) when selecting a finish or resolving a look request.
- Use the [sound design guide](references/sound-design.md) for layered cues and silent-model handoff.
- Use the [prompt guide](references/prompt-guide.md) for model constraints, formatting, and final checks.
- Use the [rendering guide](references/rendering.md) for backend setup, execution, and recovery.
