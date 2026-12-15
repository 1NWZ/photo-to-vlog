# Evaluation guide

[test-cases.json](test-cases.json) contains 12 fictional scene scenarios and five render workflow scenarios with observable acceptance criteria. The fixtures are written descriptions. The repository ships no source photos or rendered clips. No live model runs are recorded here.

## Review the render workflow

Use the `render_cases` with a test double for the video tool, or with an authorized provider and an original photo for a live check. Invoke the skill with the request as written. Verify the assistant calls the right tool for a normal video request, waits for the same job, and returns the actual result. Run the public runner's offline queue and output checks from the repository root.

```sh
python3 -B -m unittest discover -s evals -p 'test_*.py'
```

## Review prompt behavior

1. Read a scene case's `user_request` and `photo_fixture`. For a real image-input check, make or use photos you have rights to share that match the fixture. For cases that expect a prompt, add an explicit prompt-only instruction and use the matching photo. For a text-only rehearsal, also tell the agent to rehearse from the fixture description. Use the supplied zero-image or unreadable-image condition for the corresponding case.
2. Start a fresh chat with the skill installed. Give the agent the request and the input, without the expected results or the rubric. Record which host and agent you used, the skill version, input mode, and the complete response.
3. For a prompt result, apply the common criteria below and the case's `checks`. Mark each item pass or fail and note the reason, including any mismatch in time, continuity, or audio. Treat an applicable failed criterion as a failed case. For a re-upload result, apply the case checks only.

### Common prompt criteria

| Criterion | Pass condition |
| --- | --- |
| First frame | The prompt explicitly anchors the opening frame to the selected source. In a text-only rehearsal it identifies the described photo as the intended first-frame reference. |
| Timing | The requested target length is 5–8 seconds, with 6 seconds by default. There are 3–4 positive-length, contiguous shots from 0 s to the exact target. |
| Story | Each shot has one readable main action or change. At least two shots use meaningfully different framing, viewpoints, or coverage and the sequence ends on a visible payoff. |
| Continuity | The output carries salient visible anchors across shots and builds additions plausibly from the fixture. |
| Audio | The prompt directs a background instrumental bed and at least two action-linked scene sounds with a clear mix and ending. Follow explicit quiet, no-music, or mute requests as specified in the case. |
| Handoff | The response contains one copy-ready prompt. It includes practical edit guidance for known model limitations and makes accurate claims about any media output. |

## Verify rendered video separately

After the prompt passes, render it with the same photo attached and save the clip with model name and version, generation settings, whether music and sound came from the model or editing, and the actual clip duration. Keep a record of any trims or assembled segments. Inspect the exported clip at the shot boundaries and listen with headphones. Mark each criterion pass, fail, or not tested with a timestamp and a concrete observation.

| Criterion | What to verify in the exported clip |
| --- | --- |
| Opening and continuity | Compare the opening to the photo and inspect each cut for consistent identity, clothing, markings, or object geometry. Note any crop or drift. |
| Duration and edit | Check that the export matches the requested runtime to within one frame, has observable shot changes, and ends on the intended beat. Record actual boundary times. |
| Motion and transitions | Watch the clip at normal speed. Identify any deformed movement, implausible camera shifts, or discontinuity at a motivated cut, then inspect the relevant frames. |
| Music and scene sounds | Check whether the bed fits the scene, action cues align perceptibly, and the mix leaves important sounds audible. For mute requests, confirm silence. |

A valid JSON file and a passing prompt review establish only their respective checks. Report a rendered-video pass after inspecting an actual exported clip.
