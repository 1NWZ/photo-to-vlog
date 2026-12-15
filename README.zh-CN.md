# Photo to Vlog · 单图创意 Vlog

[English](README.md)

**一张照片，一个小故事。**

上传一张照片，即可生成一段 **5–8 秒的 Vlog 成片**。Skill 会以原图开场，规划 3–4 个镜头，调用已连接的视频模型生成转场、背景音乐和现场音。适合人物、旅行、宠物、美食、日常和风景照片。

**v0.3.0 状态** — 默认生成 6 秒成片。fal 渲染脚本已做离线测试，真实出片、首帧还原、主体一致性和配乐效果仍待实测。

## 安装

选择支持 [Agent Skills](https://agentskills.io/specification) 并能读取上传照片的宿主。将 `photo-to-vlog` 文件夹放进宿主的技能目录，保留其中的 `SKILL.md` 和 `references/`。

在 Codex 中，可在目标项目根目录运行以下命令。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)

```sh
mkdir -p .agents/skills
git clone https://github.com/1NWZ/photo-to-vlog.git .agents/skills/photo-to-vlog
```

在宿主中连接支持声音的图生视频工具。也可以主动启用项目提供的 [fal 渲染接口](references/rendering.md)，该方案需要 Python、FFmpeg 提供的 `ffprobe`，以及运行环境中的 fal API 密钥。

如果之前用上面的 Git 命令安装过，可在原项目运行 `git -C .agents/skills/photo-to-vlog pull --ff-only`。如果是手动复制安装，请更新整个目录，包括新增的 `scripts/`。

## 生成 Vlog

在已配置的项目里打开聊天并上传照片。在支持显式调用的客户端，可输入 `$photo-to-vlog` 并让它直接生成视频。默认 6 秒，可指定 5–8 秒内的时长，也可指定比例、氛围或模型。成片会以视频附件、播放器或可播放链接返回，取决于宿主支持。只需要提示词时，可以明确提出。

[示例](examples/)展示冬日散步、宠物日常和桌面美食的模型输入。[评估集](evals/)包含 12 个虚构场景、渲染流程验收案例和成片实测检查表。仓库提供原创规则和代码，无公司内部素材、凭据或私有接口。

## 项目文件

| 路径 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 技能元数据、执行流程和输出规范 |
| [references/](references/) | 叙事、分镜运镜、视觉质感、声音设计及提示词写法 |
| [scripts/render_fal.py](scripts/render_fal.py) | 可选的公开 fal 渲染接口、任务恢复和 MP4 验证 |
| [examples/](examples/) | 虚构输入说明与完整提示词示例 |
| [evals/](evals/) | 测试案例、提示词验收流程与成片实测标准 |
| [CHANGELOG.md](CHANGELOG.md) | 版本记录 |

[MIT 开源协议](LICENSE)
