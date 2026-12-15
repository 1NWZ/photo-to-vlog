---
name: photo-to-vlog
description: Turn a single photo into a ready-to-paste image-to-video prompt for an 8–15 second multi-shot vlog with story beats, camera directions, background music, and scene sounds. Use when a user uploads a photo for a short vlog, photo diary, or storyboarded video prompt (单图 Vlog、生视频提示词、照片分镜).
license: MIT
metadata:
  version: "0.1.0"
---

# Photo to Vlog

Use an agent that can inspect the uploaded photo. Create a short vlog that starts on that photo and develops one small event. A single readable photo is enough. Use the language of the request, or the conversation language when the user only uploads a photo.

## 1. Anchor the story in the photo

- Identify the main subject, setting, light, and two to four visible details that later shots should preserve. Anchor a person by visible face, hair, clothing, and accessories, an animal by markings and proportions, and an object or scene by its shape, color, and distinctive details. For a group, keep the visible headcount and each person's distinguishing details.
- Start the prompt with the uploaded photo as the first frame. The opening shot should begin at its original composition with motion developing from it. Preserve framing by default. When the user requests a different aspect ratio, protect the source composition and explain any fit or crop the target model will require.
- Treat additions as creative continuation. Use motion, tactile details, and a modest reveal that fit the source. Preserve ambiguous details at the level you can see and leave unseen identities, locations, and backstories unspecified.
- If the photo is missing or unreadable, ask for one readable re-upload. If several photos arrive with no lead specified, use the first readable photo and identify it in one line outside the prompt. If the user explicitly requests a text-only rehearsal, use their description and label it as such.

## 2. Plan one short sequence

- Default to **12 seconds**. Honor requested durations within **8–15 seconds**. If the user asks for a duration outside this range, use the nearest endpoint and mention the adjustment. When a named model offers fixed lengths, use a supported option inside the range if the user allows flexibility. For an exact duration the model cannot render, keep the requested story timing and give a brief segment-and-edit note.
- Write **3–6** shots with contiguous timestamps from zero to the duration. For 8–9 seconds, prefer three shots. For 10–12 seconds, use three to five. Reserve six for long enough, simple beats. Give each shot one dominant action and enough screen time to read it.
- Build an opening, a development beat, and a visible ending. Change scale or point of view when the viewer learns something new. Use a close detail, environmental cutaway, or brief POV where it serves the story. Choose cuts, matching action, or lens occlusion based on what moves through the frame. One motivated transition is often enough.
- Keep camera motion coherent with the action. Describe the position and motion without stacking conflicting movements. Match the photo's palette and lighting, then apply any user-directed finish consistently. CCD texture, fisheye, and handheld footage are options driven by the image or brief.

## 3. Write for the video model

Return one copy-ready prompt block containing:

1. Total duration, first-frame instruction, and source-specific continuity anchors.
2. A timed shot list. Each entry names the framing, camera movement or locked position, one readable action, and any relevant cut or transition. End on a deliberate held image, action payoff, or settling motion.
3. Visual treatment and audio direction. Describe an original instrumental bed by mood, instrumentation, and pulse. Cue two or more plausible scene sounds at their corresponding actions or times and keep them intelligible under the music. Use an instrumental closing beat or natural tail when it suits the ending. Honor explicit quiet, no-music, or mute requests.

The deliverable is the prompt. When the target model is silent or lacks clip-length controls, also give a short edit note that keeps the same timing and explains how to assemble the picture or add music and scene sounds. For an unknown model, keep the prompt portable and preserve the audio direction for use in generation or editing. Report media output only if a separate render actually ran and produced a verified file.

## References

- Choose a plausible beginning, change and payoff with [storytelling patterns](references/storytelling.md).
- Use the [cinematography guide](references/cinematography.md) to time shots and connect viewpoints.
- Use [visual styles](references/visual-styles.md) when selecting a finish or resolving a look request.
- Use the [sound design guide](references/sound-design.md) for layered cues and silent-model handoff.
- Use the [prompt guide](references/prompt-guide.md) for model constraints, formatting, and final checks.
