# Photo to Vlog

[简体中文](README.zh-CN.md)

**One photo. A whole little story.**

Upload one photo to generate a **5–8 second vlog video**. The skill uses your photo as the first frame, plans a short story over 3–4 shots, and calls a connected video model to render transitions, background music, and scene sounds. It works with portraits, travel, pets, food, daily scenes, and landscapes.

**v0.3.0 status** — The default video duration is 6 seconds. The fal runner has offline tests. Live model rendering, first-frame fidelity, subject consistency, and music quality remain untested.

## Install

Use a host that supports [Agent Skills](https://agentskills.io/specification) and can inspect an uploaded photo. Place the `photo-to-vlog` directory in the host's skill directory. Keep `SKILL.md` and `references/` together.

For a Codex project, run this from the project root. [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)

```sh
mkdir -p .agents/skills
git clone https://github.com/1NWZ/photo-to-vlog.git .agents/skills/photo-to-vlog
```

Connect an image-to-video tool with audio support in that host. The skill can also use the bundled [fal runner](references/rendering.md) after you opt in to that backend. The runner uses a public API and requires FFmpeg's `ffprobe`, Python, and a fal key in the runtime.

If you installed the previous version with the Git command above, run `git -C .agents/skills/photo-to-vlog pull --ff-only` in the project. For a manually copied installation, refresh the entire skill directory, including the new `scripts/` folder.

## Generate a vlog

Open a chat for the configured project and attach a photo. Where explicit invocation is supported, enter `$photo-to-vlog` and ask it to generate the video. The default is 6 seconds. You can specify a duration from 5 to 8 seconds, an aspect ratio, a mood, or a model. The chat returns the rendered video as an attachment, preview, or playable result link, depending on the host. If you only want the text, ask for the prompt explicitly.

The [examples](examples/) show model inputs for a winter walk, a quiet pet moment, and a tabletop food vlog. The [evals](evals/) cover 12 fictional scenes, render workflow scenarios, and a separate checklist for live video tests. The repository contains original instructions and code, with no company-internal assets, credentials, or private interfaces.

## Project files

| Path | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | Skill metadata, workflow, and output instructions |
| [references/](references/) | Storytelling, camera work, visual styles, sound design, and prompt formatting |
| [scripts/render_fal.py](scripts/render_fal.py) | Optional public fal renderer, job resumption, and MP4 verification |
| [examples/](examples/) | Annotated fictional inputs and complete sample prompts |
| [evals/](evals/) | Test cases and instructions for reviewing prompts and rendered videos |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

[MIT License](LICENSE)
