# Prompt guide

Use concrete prose the model can stage. Build it as an input to generation, or as a copy-ready block when the user explicitly requests the prompt. Each shot should communicate camera placement, motion, the physical action, and the visual result of the action. Replace labels such as “cinematic magic” with observable details such as “diffuse blue window light,” “a slow sideways drift,” or “a gloved hand fills the frame before the cut.”

```text
Create a [duration]-second image-to-video vlog. Use the uploaded photo as the first frame. Preserve [visible continuity anchors] across every shot.

[start]–[end] s: [Framing and camera behavior]. [Action that leads into the next shot].
[…repeat for 3–6 contiguous shots, ending at the requested duration…]

Picture: [Lighting, palette, texture, and aspect ratio if requested].
Audio: [Original instrumental bed and pulse]. [Timed scene sounds and how they sit against the music]. [Ending].
```

Select image-to-video and attach the photo in the model's first-frame field when it offers one. If the model only accepts a general reference image, frame fidelity is a prompt instruction subject to that model's controls. Match any separate length and aspect ratio settings to the brief where supported. With a fixed duration that cannot match the request, keep the master timeline and explain the edit needed to land on it. When one short call cannot cover the timeline, plan adjoining shots with the same anchors and motivated cuts.

Before returning the prompt, confirm that timestamps start at zero, meet without gaps or overlap, and end at the stated duration. Check that actions fit their shots, additions follow naturally from the photo, and the ending is visible. Keep audio directions actionable whether the rendering path is audio-capable or silent.
