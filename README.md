# Photo to Vlog

[简体中文](README.zh-CN.md)

**One photo. A whole little story.**

Upload one photo to get a ready-to-paste prompt for an **8–15 second vlog**. The skill starts on your photo, develops a short story over 3–6 shots, and directs the camera, transitions, background music, and scene sounds. It works with portraits, travel, pets, food, daily scenes, and landscapes.

**v0.1.0 status** — Video generation, first-frame fidelity, subject consistency, and audio quality have yet to be tested on a video model. The repository ships text instructions and examples. A separate image-to-video model renders the clip.

## Install

Use a host that supports [Agent Skills](https://agentskills.io/specification) and can inspect an uploaded photo. Place the `photo-to-vlog` directory in the host's skill directory. Keep `SKILL.md` and `references/` together.

For a Codex project, run this from the project root. [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)

```sh
mkdir -p .agents/skills
git clone https://github.com/1NWZ/photo-to-vlog.git .agents/skills/photo-to-vlog
```

Open a chat for that project, attach one photo, and ask for a short vlog prompt. In Codex clients with explicit invocation, you can enter `$photo-to-vlog`. You can also supply a duration, aspect ratio, mood, or target model. The default is 12 seconds.

If your assistant can see images and does not load Agent Skills, you can provide [SKILL.md](SKILL.md) as instructions with your photo and share the linked references as needed.

## Use the prompt

1. Attach the same photo to your video model and choose its first-frame control if available.
2. Paste the prompt and set the duration and aspect ratio in the model's controls where supported.
3. If the model outputs silent video, use the prompt's music and sound cues in an editor.

The [examples](examples/) show a winter walk, a quiet pet moment, and a tabletop food vlog. The [evals](evals/) include 12 fictional scenarios, expected prompt behavior, and a separate checklist for future video tests. The repository contains original text and uses no private assets, credentials, or proprietary API integrations.

## Project files

| Path | Contents |
| --- | --- |
| [SKILL.md](SKILL.md) | Skill metadata, workflow, and output instructions |
| [references/](references/) | Storytelling, camera work, visual styles, sound design, and prompt formatting |
| [examples/](examples/) | Annotated fictional inputs and complete sample prompts |
| [evals/](evals/) | Test cases and instructions for reviewing prompts and rendered videos |
| [CHANGELOG.md](CHANGELOG.md) | Version history |

[MIT License](LICENSE)
