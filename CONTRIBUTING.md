<a name="top"></a>![为 AI Skill Tree 做贡献](assets/contributing-2.png)

[首页](README.md) · [全部主题](README.md#浏览主题) · [质量清单](#我们看重什么) · [审核流程](#审核与合并) · [English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · [Tiếng Việt](CONTRIBUTING.vi.md)

> 本文是贡献指南的中文版（默认版本）；其他语言：[English](CONTRIBUTING.en.md) · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · [Tiếng Việt](CONTRIBUTING.vi.md)。

**刚接触 GitHub？** 登录后点击仓库顶部的 **Issues** 标签页即可。Issue 是发给维护者的公开消息，你不需要编辑任何文件就能推荐资源。

最简单的帮忙方式，是分享一个你实际用过的资源，并告诉我们你用它做了什么、学到了什么。

| 你的情况 | 从这里开始 |
| --- | --- |
| 有一个有用的链接，两分钟空闲 | [推荐一个链接](#推荐一个链接) |
| 发现失效链接、重复条目或错误难度 | [修正条目](#修正条目) |
| 已经准备好链接，想自己添加 | [编辑目录](#编辑目录) |
| 写了一份实操教程 | [撰写指南](#撰写指南) |

## 推荐一个链接

1. 打开相关[主题](README.md#浏览主题)，选择最贴近的技能。先在页面里搜索标题或 URL，确认没有重复。
2. 选择 **Issues → New issue → Suggest a resource**（推荐资源）。粘贴原始 URL 和技能页面；如果拿不准放在哪个技能下，说明读者能学到什么。
3. 标题可以写成“为运行 Ollama 添加一篇入门教程”这样的句子。说明你尝试了什么、是否收费、是否需要登录。如果你与发布者没有关系，填写“None”。点击 **Create** 提交。

例如：“我用这篇教程把本地模型接入了 Python 脚本。第一个示例无需云端 API Key 就能打印回复，但需要先启动 Ollama。”

如果已经提交了 issue，就不必再提 pull request。

## 修正条目

选择 **Issues → New issue → Report a catalog problem**（报告目录问题）。请写明技能页面、当前标题以及发生了什么：页面迁移请附上新 URL（如果找到了），重复条目请同时给出两条记录。仅有登录提示或地区限制并不能证明页面已失效。

更习惯提 pull request？可以直接原位修正现有记录；如果要把条目移到其他技能下，请在同一次修改中删除旧条目。

## 我们看重什么

- 直接链接到原始文档、论文、代码仓库、视频或教程。保留必要的标识符（例如 YouTube 视频 ID），去掉推荐码和跟踪参数。
- 在未登录的浏览器中检查链接，并在 issue 或 pull request 中说明访问限制。切勿分享临时下载链接、凭据或私人文件。
- 按主要学习目标归入一个技能。例如，用编程助手搭建 MCP 服务器的教程应归入 AG-201。
- 使用发布者原标题和公开作者署名。避免营销式夸大、复制付费墙内容或批量堆砌链接；也欢迎分享自己的作品，但请说明利益关系。
- 新增主题或大批量导入时，请先在 issue 里发起讨论，给出几个示例以及它们填补的空白。

## 编辑目录

这条路径是可选的。**Fork** 是仓库的副本，**branch**（分支）用来收拢你的修改，**pull request** 则请维护者审核并合并。如果你不想走这些流程，直接[推荐一个链接](#推荐一个链接)即可。

Fork 仓库并创建一个分支。在 [browse](browse/) 下找到对应技能，并在 [resources](resources/) 下找到同路径的 JSON 文件。例如 [AG-101](browse/agents/ag-101.md) 来自 [ag-101.json](resources/agents/ag-101.json)。

在 `resources` 数组末尾追加一个对象，并在前一个对象后补上逗号。下面的示例已存在于 AG-101，请换成你自己的 URL。

```json
{
  "title": "Welcome to the Training Agents course · Hugging Face",
  "type": "Course",
  "url": "https://huggingface.co/learn/training-agents-course",
  "level": 1
}
```

| 字段 | 规则 |
| --- | --- |
| `title` | 必填。使用原始标题。 |
| `url` | 必填。唯一的公开 HTTPS 地址。 |
| `type` | 必填。取值为 `Article`、`Course`、`Docs`、`Paper`、`Repo`、`Tool`、`Video`、`X` 之一。 |
| `level` | 1 到 4 的整数。不确定可省略，条目会出现在“未分级”下。 |
| `author` | 可选。创作者或机构的公开名称。 |

难度等级按读者**开始之前**需要具备的能力来选。

| 等级 | 前置要求 |
| --- | --- |
| 1 · 入门 | 零基础也能跟着做下来。 |
| 2 · 进阶 | 了解基本工作流程，能修改示例。 |
| 3 · 高级 | 能独立调试系统或评估方案取舍。 |
| 4 · 专家 | 需要专业知识才能复现研究或实现复杂方法。 |

在仓库根目录用 Python 3.10 或更高版本运行以下命令，无需安装任何软件包。

```sh
python3 scripts/catalog.py
python3 scripts/catalog.py --check
git diff --stat
```

提交 JSON、重新生成的 `browse/` 页面，以及更新后的 README 统计数。生成脚本会覆盖对技能页面的手工修改。校验会拦截格式错误的记录、重复的 URL 字符串和过期页面，但不会访问外部网站，也无法识别所有等价 URL。

## 撰写指南

1. 把[文章模板](articles/TEMPLATE.md)复制到 `articles/<主题>/<短标题>.md`，例如 `articles/agents/test-a-tool-call.md`；文件名使用小写单词并以连字符分隔。
2. 用中文撰写（英文投稿也欢迎）。写明技能、目标读者和最终成果，包含环境准备、费用、测试过的版本、可复现的示例以及判断是否成功的方法。
3. 注明素材来源，只使用有权分享的内容。从示例和截图中移除个人信息与密钥；如需署名，请提供公开署名。
4. 在[文章索引](articles/README.md)中加上相对链接，并在 GitHub 上预览 Markdown，再按步骤在干净环境中重跑一遍。

如果文章发布在其他站点，请把它作为 `Article` 类型的资源链接提交。

## 审核与合并

向 `main` 分支提交 pull request，标题要聚焦，例如 `为 AG-201 添加 MCP 调试教程`。说明你测试了什么、关联相关 issue，并披露利益关系。

维护者会检查相关性、原创性、访问条件与归类是否合适，可能会要求缩小修改范围、建议已有的技能或拒绝重复内容。请在同一分支继续更新。合并后贡献即进入本仓库；发布到网站是单独的步骤。

## 贡献条款

提交原创作品即表示你同意以 [MIT + NO CLAUDE (MITNC-1.0)](LICENSE) 许可证共享该作品。只提交你有权授权的作品；对于他人的文章或视频，请分享原始链接并注明创作者。

[返回顶部](#top) · [回到 AI Skill Tree](README.md)
