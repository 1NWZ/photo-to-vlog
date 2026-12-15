# Photo to Vlog · 单图创意 Vlog

[English](README.md)

**一张照片，一个小故事。**

上传一张照片，即可得到一段能直接粘贴进视频模型的 **8–15 秒 Vlog 提示词**。Skill 以原图开场，用 3–6 个镜头展开一件小事，并写明景别、运镜、转场、背景音乐和现场音。适合人物、旅行、宠物、美食、日常和风景照片。

**v0.1.0 状态** — 尚未用视频模型实测成片、首帧还原、主体一致性或音频效果。仓库提供文本指令与示例，实际出片需要单独使用图生视频模型。

## 安装

选择支持 [Agent Skills](https://agentskills.io/specification) 并能读取上传照片的宿主。将 `photo-to-vlog` 文件夹放进宿主的技能目录，保留其中的 `SKILL.md` 和 `references/`。

在 Codex 中，可在目标项目根目录运行以下命令。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

```sh
mkdir -p .agents/skills
git clone https://github.com/1NWZ/photo-to-vlog.git .agents/skills/photo-to-vlog
```

打开该项目的聊天，上传一张照片，然后请助手生成一段短 Vlog 提示词。在支持显式调用的 Codex 客户端也可输入 `$photo-to-vlog`。默认 12 秒，可指定时长、比例、氛围或目标模型。

如果你的助手能看图，但不支持加载 Agent Skills，可在上传照片时一起提供 [SKILL.md](SKILL.md)，需要时再补充对应参考文档。

## 使用提示词

1. 把同一张照片上传到图生视频模型，模型有首帧选项时，将照片设为首帧。
2. 粘贴提示词，并在模型支持时设置对应的时长和画面比例。
3. 如果模型只输出静音画面，在剪辑软件里按提示词的时间点添加配乐和现场音。

[示例](examples/)包含冬日散步、宠物日常和桌面美食三个场景。[评估集](evals/)包含 12 个虚构场景、提示词验收要求，以及供未来实测使用的成片检查表。仓库仅含原创文本，无私有素材、凭据或专有接口集成。

## 项目文件

| 路径 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 技能元数据、执行流程和输出规范 |
| [references/](references/) | 叙事、分镜运镜、视觉质感、声音设计及提示词写法 |
| [examples/](examples/) | 虚构输入说明与完整提示词示例 |
| [evals/](evals/) | 测试案例、提示词验收流程与成片实测标准 |
| [CHANGELOG.md](CHANGELOG.md) | 版本记录 |

[MIT 开源协议](LICENSE)
