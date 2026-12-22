# ContextDock

**让 Codex 换个会话也能接着做。** 用本地 Markdown 记录项目决定、验证结果和可复用经验，按当前目录和关键词找回需要的内容。

[English](README_EN.md) · [完整使用手册](docs/guide.md) · [免安装体验](#demo) · [贡献指南](CONTRIBUTING.md) · [MIT 许可证](LICENSE)

> **“上周那份月报，接着做。先告诉我哪版确认过，还有什么没查。”**
>
> 在示例项目里，最后确认的是 v2。v3 只是排版草稿。下次要先核对退款归属月份，再更新摘要与明细。打开 [这张交接卡](examples/demo-workspace/projects/monthly-report.md) 就能看到依据。

ContextDock 把这类线索保存在你自己的目录里。原项目不用搬家，已有进度文档继续作为依据。打开新会话时，Codex 可以先找相应卡片，再核对原件，避免把最新修改的草稿误当成定稿。

## 谁可以用

| 工作 | 新会话里可以这样问 | 试读虚构示例 |
|---|---|---|
| 日常办公 | “沿用上次确认的月报口径，列出还要核对的数字。” | [月报交接](examples/demo-workspace/projects/monthly-report.md) |
| 论文与研究 | “继续写综述，哪些结论还缺原始出处？” | [文献核查](examples/demo-workspace/projects/research.md) |
| 内容创作 | “按上次确认的编辑要求检查草稿，先不要发布。” | [编辑约定](examples/demo-workspace/experience/editorial.md) |
| 学习 | “从上次做错的题型开始，先让我自己做一道。” | [练习记录](examples/demo-workspace/projects/study.md) |
| 软件开发 | “接着做导入功能，先确认通过了哪些测试。” | [开发交接](examples/demo-workspace/projects/import.md) |

<a id="demo"></a>
## 先试一次，不改全局配置

需要 **Python 3.11+**。命令行只依赖标准库。没有 Git 也可以下载 [源代码 ZIP](https://github.com/Answerjy/ContextDock/archive/refs/heads/main.zip)，解压后在框架根目录打开终端，跳过前两行。

```powershell
git clone https://github.com/Answerjy/ContextDock.git
cd ContextDock
python skills/contextdock/scripts/contextdock.py lookup "月报" --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py show projects/monthly-report.md --home examples/demo-workspace
```

第一条查询返回 `projects/monthly-report.md 月报交接`，第二条显示正文。试着把“月报”换成“文献”“编辑”“练习”或“导入”。示例库只含虚构内容，请将真实记录放在仓库外。

## 接入 Codex

以下示例使用 Windows PowerShell。先查看 [将追加的规则](templates/agents.md)，确认使用的是独立的、自己控制的私人目录。

```powershell
$privateDir = Join-Path $HOME 'ContextDock-Private'
python scripts/install.py "$privateDir"
```

安装器将用户技能复制到 `~/.agents/skills/contextdock`，在 Codex 全局 `AGENTS.md` 追加带标记的规则，并在私人目录下保存原规则备份和卸载清单。它不会迁移你的项目或自动导入历史记录。

在**实际项目文件夹**中新开 Codex 会话，试试下面两条请求。

1. **登记项目**　“使用 $contextdock 登记当前项目。先检查已有进度文档，保留已确认版本、待核实项和下一步。不要修改项目源文件。”
2. **换个会话验证**　“使用 $contextdock 只读接续当前项目。先说说上次确认了什么、依据在哪、下一步做什么。”

平时可以自然提问。如果没有自动触发，明确写出 `$contextdock`。需要移除时在框架根目录用同一私人路径运行 `python scripts/install.py "$privateDir" --uninstall`。私人卡片会保留。

## 数据如何流动

| 环节 | 实际行为 |
|---|---|
| 查找 | 本地脚本匹配项目根目录或完整标签，默认最多返回 5 个标题和相对路径 |
| 读取 | 按需查看单卡正文，默认最多 1,200 个字符。复杂任务回查项目原件 |
| 更新 | 技能引导 Codex 核实、查重并更新记录。候选偏好和技能建议单独存放，确认后才启用 |
| 回顾 | `pending` 对比你提供的会话清单和本地检查点，只返回有变化的编号 |

**边界与隐私**　当前面向 Codex，主要在 Windows 上验证。没有后台进程、定时抓取、向量数据库或额外的模型 API。调用和写回取决于会话权限及模型判断。字符限制不等于 Token 预算，实际用量取决于任务。

查询脚本在本机运行。被 Codex 读取的内容会进入模型上下文。请勿保存密钥、完整聊天或无关的第三方资料，也不要上传私人库、安装副本和 `.state`。参阅 [隐私与备份](docs/guide.md#privacy)。

## 更多资料

[记录格式](docs/guide.md#cards) · [命令速查](docs/guide.md#cli) · [历史整理](docs/guide.md#history) · [迁移与卸载](docs/guide.md#remove) · [故障排查](docs/guide.md#help) · [版本记录](CHANGELOG.md)

项目接续与按需选读的设计受到 [AI Workbench](https://github.com/AIPanda0222/ai-workbench) 启发。
