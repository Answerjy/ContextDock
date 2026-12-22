<p align="center">
  <img src="docs/assets/cover.png" width="100%" alt="ContextDock — 让 Codex 按你的习惯工作">
</p>

<p align="center">
  <strong>中文</strong> · <a href="README_EN.md">English</a> · <a href="#demo">免安装体验</a> · <a href="docs/guide.md">使用手册</a> · <a href="CONTRIBUTING.md">参与贡献</a> · <a href="LICENSE">MIT</a>
</p>

# ContextDock · 给 Codex 一份你能编辑的个人说明书

> “陪我练习时，一次只问一题。答错先给提示。要是我只查一个定义，直接告诉我就行。”

这句话里，最值得保留的是最后一句。你希望 Codex 记住自己的习惯，也希望它知道**什么时候别用这条习惯**。

ContextDock 是一个 Codex Skill，配套一套本地 Markdown 记录和 Python 查询工具。你可以让 Codex 整理个人偏好、项目决定和反复用到的做法。**新偏好先列为候选，由你决定是否启用。** 下次换会话、换项目，仍能按任务找回这份约定。

## 看一条偏好如何生效

![PowerShell 实际输出回放：查找候选学习偏好，确认后重建索引，在另一个目录查到生效的卡片](docs/assets/personalize.gif)

这是用虚构资料实跑的 **CLI 回放**。`dock` 是演示用的 PowerShell 函数。动画展示规则从候选变成可检索记录的过程，具体如何回复由 Codex 结合当前任务判断。[复现全部命令](docs/personalization.md)

### 同一句「继续」，每个人接着做的事都不同

| 你希望 Codex 怎么配合 | 适合记在哪里 | 下次可以怎么说 |
|---|---|---|
| 学习时先让我答，答错给提示 | [个人偏好](examples/demo-workspace/profile/learning.md) | “继续练习，先别给答案。” |
| 月报沿用已确认的 v2，v3 只看排版 | [项目交接](examples/demo-workspace/projects/monthly-report.md) | “继续月报，先核对退款月份。” |
| 通讯稿先写读者要做什么，内部纪要例外 | [编辑经验](examples/demo-workspace/experience/editorial.md) | “按我的通讯稿习惯审一遍。” |
| 导入功能要验证重复书目与空作者 | [开发记录](examples/demo-workspace/projects/import.md) | “接着做导入，先补缺失的测试。” |

**反复做同一类工作？** 让 Codex 对照已有技能，找出哪些步骤值得做成你自己的 Skill。工作台会把建议和已确认的偏好分开。创建、安装新技能需要另行确认。

<a id="demo"></a>
## 先试两条命令

需要 Python 3.11+，查询工具只用标准库。下面的操作只读示例库，不修改全局设置。也可[下载 ZIP](https://github.com/Answerjy/ContextDock/archive/refs/heads/main.zip) 解压，在框架根目录跳过前两行。

```powershell
git clone https://github.com/Answerjy/ContextDock.git
cd ContextDock
python skills/contextdock/scripts/contextdock.py candidates "学习" --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py show profile/learning.md --home examples/demo-workspace
```

你会看到这条候选偏好的正文。把第一条查询的 `candidates` 换成 `lookup`，结果应为空，因为它还没有生效。想看生效的项目卡，可试 `lookup "月报"`。

## 用到自己的项目里

以下为 Windows PowerShell 示例。先查看[将要追加的全局规则](templates/agents.md)，确保私人目录在框架仓库之外，并由你控制。

```powershell
$privateDir = Join-Path $HOME 'ContextDock-Private'
python scripts/install.py "$privateDir"
```

安装器把技能复制到 `~/.agents/skills/contextdock`，在 Codex 全局 `AGENTS.md` 追加带标记的规则，在私人库 `.state` 保存备份和卸载清单。你的项目留在原地。安装器不会导入历史聊天。

在实际项目目录新开 Codex 会话，按顺序试三句话：

1. **定习惯**　“使用 $contextdock 把我的练习方式列为候选。一次一题，等我回答再点评。只查概念时直接回答。”
2. **确认范围**　“我确认启用这条偏好，仅用于练习。更新索引，核对是否能查到。”
3. **换个会话验证**　“使用 $contextdock 查我的学习偏好，然后陪我练习 SQL。”再问“什么是索引？只查定义。”对比两次回复。

日常可以自然提问。如果没触发，明确写 `$contextdock`。需要卸载时在框架根目录使用原私人路径运行 `python scripts/install.py "$privateDir" --uninstall`。私人记录保留。

## 它如何知道该读什么？

- **找记录。** 按当前项目路径或完整标签匹配，默认最多返回 5 条路径与标题。标签匹配不做全文语义搜索。
- **读原文。** 每次 `show` 默认最多显示 1,200 个字符。项目有进度文档时优先核对原件。字符上限不等于 Token 预算。
- **做维护。** Codex 在会话中按需整理，确认后可更新偏好。`pending` 只比较提供的会话清单和处理进度。没有后台监听、定时抓取或额外模型 API，不能保证每轮写回。

**隐私边界**　查询脚本在本机运行，交给 Codex 的片段会进入模型上下文。不要提交真实私人库、安装副本、`.state` 或凭据。当前主要在 Windows 验证。

[记录格式](docs/guide.md#cards) · [命令速查](docs/guide.md#cli) · [历史整理](docs/guide.md#history) · [隐私与备份](docs/guide.md#privacy) · [迁移与卸载](docs/guide.md#remove) · [故障排查](docs/guide.md#help) · [版本记录](CHANGELOG.md)

项目接续与按需选读的设计受到 [AI Workbench](https://github.com/AIPanda0222/ai-workbench) 启发。
