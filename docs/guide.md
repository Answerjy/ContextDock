# ContextDock 使用手册

适用版本 **0.1.0 本地试用版** · 命令示例使用 Windows PowerShell · 示例项目和数据均为虚构

ContextDock 帮助 Codex 在新会话里找到上次确认的版本、需要核对的原件和下一步。项目文件可以留在原来的位置。你只需要在 Codex 中打开实际工作的目录。

**已经安装？** 直接从 [日常使用](#daily) 开始。**第一次接触？** 先用 [免安装演示](#demo) 验证查找方式，再决定是否修改用户级配置。

[安装](#install) · [日常使用](#daily) · [项目登记与移动](#projects) · [记录格式](#cards) · [命令与配置](#cli) · [历史整理](#history) · [隐私与备份](#privacy) · [升级与卸载](#remove) · [故障排查](#help)

<a id="demo"></a>
## 1. 两分钟试用

准备 Python 3.11 或更高版本。查询脚本仅用 Python 标准库。先把框架源码下载或克隆到独立目录，再在含 `README.md`、`scripts` 和 `skills` 的框架根目录打开 PowerShell。

```powershell
python --version
python skills/contextdock/scripts/contextdock.py lookup demo --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py show projects/demo.md --home examples/demo-workspace
```

第一条查询应该返回记录路径和标题，第二条按这个路径显示正文。

```text
projects/demo.md Demo notebook
Open the notebook project's README to verify the current sample version. Fictional example.
```

演示只读，不安装技能，不修改 Codex 全局规则。这里的 `--home` 指向包含 `config.toml` 的示例库。请勿将真实资料放入示例目录。

<a id="install"></a>
## 2. 安装与验证

### 选择三个位置

| 位置 | 放什么 | 例子 |
|---|---|---|
| 框架目录 | 通用技能源码、安装工具、模板、测试 | `ContextDock` |
| 私人目录 | 你的项目卡、个人偏好、经验和索引 | 用户主目录下的 `ContextDock-Private` |
| 实际项目目录 | 代码、论文、图表、README 等原件 | 任意有访问权限的项目文件夹 |

框架和私人目录不能相同或互相包含。选择独立的本地目录，避免把私人库放进公开仓库或自动同步的文件夹。已有安装的用户沿用原私人路径，**不要为试用这篇手册重复安装**。

### 首次安装

确认 Codex 能使用本地用户级技能，且当前用户有权写入私人目录、技能目录和 Codex 配置目录。先查看 `templates/agents.md` 中将要追加的指令。在框架根目录执行以下命令。

```powershell
$privateDir = Join-Path $HOME 'ContextDock-Private'
python scripts/install.py "$privateDir"
```

如果希望放到其他磁盘，将 `$privateDir` 设为自己的绝对路径。记住该路径，卸载时需要使用它。安装程序会做以下修改。

- 在私人目录创建分类文件夹和 `config.toml`，已有配置会保留。安装器不会导入历史、生成个人画像或创建 Git 仓库。
- 将核心技能复制到 `~/.agents/skills/contextdock`。其中的 `home.local.json` 保存私人目录位置。
- 在 `CODEX_HOME` 指向的目录中追加 `AGENTS.md` 受管段落，未设置时使用 `~/.codex`。保留原有内容。
- 在私人目录 `.state` 保存全局规则备份与 `installation.json`。请保留这两项。

### 验证安装

以下变量仅在当前 PowerShell 窗口有效。以后新开窗口需要重新设置 `$tool`。已安装的脚本通过本地指针找到私人库，通常无需再传 `--home`。

```powershell
$tool = Join-Path $HOME '.agents/skills/contextdock/scripts/contextdock.py'
python $tool check
```

空库返回 `0 records []`。已有记录时数字会更大。空列表仅表示未发现工具能检查的重复项或缺失目录。

重新开启 Codex 会话，在一个普通项目目录中输入下面的请求。

> 使用 $contextdock 只读检查当前目录有没有对应项目卡。告诉我命中的卡片和依据，没有记录就直接说明，不要创建文件。

能调用查询脚本且没有访问错误，就完成了基本验证。新库查不到记录是正常现象。

<a id="daily"></a>
## 3. 日常使用

### 从一个新项目开始

假设你准备做一个“读书清单”应用。新建一个普通文件夹，用 Codex 打开它。无需在框架或私人目录中创建应用。

**第一次工作**时，告诉 Codex 哪些决定需要延续。

> 这是长期项目“读书清单”。用 ContextDock 登记当前目录，别名是 BookLog。第一版只做本地导入和搜索。项目已有进度文档就沿用它，个人笔记放私人库。

**结束一个阶段**时，如果希望确保交接，可以明确提出要求。

> 记录今天实际通过的测试、还没验证的部分和下次从哪里继续。不要把草稿标成我确认的版本。

**下次在同一文件夹开启新会话**，先确认能否正确接上。

> 继续读书清单。先核对上次记录和当前文件，用三句话说明现在做到哪、依据在哪、下一步做什么。先别改文件。

如果你在其他目录里，可以明确说“查 BookLog 的项目卡”。查到记录只说明找到了线索。执行修改前仍要核对实际路径和权限。

### 常用说法

| 目的 | 可以直接对 Codex 说 |
|---|---|
| 普通问答 | “解释一下这个公式。”无需主动调用工作台 |
| 强制查找 | “使用 $contextdock 查我上次确认的导入规则，列出依据。” |
| 只读了解项目 | “只读查看项目进度，不写项目文件或工作台。” |
| 保留重要经验 | “这次修复已复测通过。记录适用条件、判断方法和例外，已有相同记录就更新。” |
| 纠正旧记忆 | “旧的导入限制已经取消，帮我找出相关记录并标为过期。” |
| 核对个人偏好 | “区分已确认偏好和候选，告诉我每一项来自哪里。” |
| 发现技能机会 | “哪些重复工作值得做成 Skill？先和已有技能比较，只给建议。” |
| 跳过历史 | “本次只依据附件作答，不额外查询或更新工作台。” |

### 哪些事情会自动发生

Codex 根据全局规则和当前任务决定是否调用技能。上下文足够时可直接工作。重要阶段结束或出现经过验证的可复用方法时，技能会引导 Codex 查重、更新和复核。普通维护静默进行，重要经验、冲突、候选技能和失败会简短提示。

用户明确要求只读时不写回。长期偏好、正式新技能和核心规则变化要先确认。候选记录本身不会安装技能。当前版本没有后台监听、定时任务或 Hooks，关闭会话后不会继续整理。重要交接可以主动要求 Codex 复述写入位置和验证结果。

<a id="projects"></a>
## 4. 项目登记、移动与归档

- **已有项目**。有权威进度文档时，项目卡只写文件位置、已确认约束和接续入口。版本与测试结论以当前原件为准。
- **第三方项目**。学习笔记和个人决定保存在私人目录。无需给上游仓库添加个人文件。
- **临时任务**。一次性翻译或小修改通常无需登记。创建或打开文件夹本身不会自动生成卡片。
- **项目改名或移动**。告诉 Codex 旧位置和新位置，核对后修改原卡的 `root`、别名及正文中的路径。运行 `reindex`，再从新目录和旧目录分别做一次不带关键词的查询。旧目录不应再因原路径命中该卡。
- **项目结束**。将卡片移入 `archive` 并重建索引。恢复时移回原分类，核对状态和路径，再重建索引。

多个子项目共用一个父目录时，尽量打开具体子项目。父子项目都命中时，要先确认本次操作对象。

<a id="cards"></a>
## 5. 私人记录的组织方式

| 私人目录 | 适合保存 |
|---|---|
| `profile/` | 已确认偏好、环境说明、阶段目标 |
| `projects/` | 项目入口、交接线索、个人学习进度 |
| `knowledge/` | 能跨任务复用的方法与判断依据 |
| `experience/` | 已经验证的排错过程、适用条件与例外 |
| `candidates/` | 待确认的偏好和技能建议 |
| `archive/` | 退出常规检索的历史记录 |
| `.state/` | 索引、历史处理进度、安装清单和备份 |

### 手工写一张卡

日常交给 Codex 维护即可。希望手工编辑时，可以参考框架下的 `templates/record.md`，在私人目录保存为 UTF-8 文本，例如 `projects/booklog.md`。

```markdown
+++
title = "读书清单 · 项目交接"
tags = ["读书清单", "BookLog", "书目导入"]
status = "active"
+++
项目进度见 docs/status.md。已验证普通 CSV 导入，重复书目仍待测试。
下次先看 tests/import_cases.csv，再确认重复项的处理规则。
来源为本项目的导入测试记录。
```

要通过目录自动定位，在结束分隔符前加一行 `root = "D:/Projects/BookLog"`，并换成真实存在的绝对路径。Windows 路径建议使用正斜杠。每个受索引目录下的 Markdown 文件都需要这种 TOML 头部。普通说明请放在私人库根目录。

| status | lookup | candidates | show |
|---|---|---|---|
| `active` 已生效 | 可命中 | 不显示 | 可读 |
| `candidate` 待确认 | 不显示 | 可命中 | 可读 |
| `stale` 已过期 | 不显示 | 不显示 | 不可读 |
| `disabled` 已停用 | 不显示 | 不显示 | 不可读 |

**状态由 status 字段控制。** 只把文件移进 `candidates/` 不会使它自动变为候选。修改状态、目录、标签或内容后执行 `python $tool reindex`。有旧索引时，手工变更不会自动同步。

<a id="cli"></a>
## 6. 命令与检索配置

以下命令使用已安装的副本。将示例路径替换成你的实际路径。按名称查看卡片时，使用查询结果左侧的相对路径。

```powershell
$tool = Join-Path $HOME '.agents/skills/contextdock/scripts/contextdock.py'
python $tool lookup
python $tool lookup "书目导入"
python $tool lookup --cwd "D:\Projects\BookLog"
python $tool show projects/booklog.md
python $tool candidates
python $tool candidates "部署"
python $tool check
python $tool reindex
```

| 命令 | 用途和边界 |
|---|---|
| `lookup [关键词]` | 返回有效卡的相对路径和标题。省略关键词时只按当前目录匹配 |
| `show 相对路径` | 返回一张有效卡或候选卡的正文开头。没有返回全文时到私人目录查看原件 |
| `candidates [关键词]` | 查询候选，也受返回条数限制。需要完整盘点时直接核对候选目录和状态 |
| `check` | 重新扫描卡片，报告去空白后正文相同、根目录重复、根目录不存在。不会修复或刷新索引 |
| `reindex` | 重新扫描并写入 `.state/index.json`，同时报告上述问题。不会自动合并卡片 |
| `pending 清单.json` | 对比历史处理进度，只列新增或更新时间变化的会话编号 |

通用选项 `--home` 指定私人库根目录，`--cwd` 指定用于项目匹配的工作目录。直接运行框架源码时须提供 `--home`。不指定时，已安装副本读取 `home.local.json`。

### 为什么会命中某张卡？

工作目录等于 `root` 或位于其下时会命中。查询文字包含一条完整标签也能命中，英文忽略大小写。两类命中可以同时出现，路径通常权重更高。标题与正文不会做全文搜索。

例如标签为“书目导入”，查询“检查书目导入”可以命中，只查“导入”则不能靠这个标签命中。要排除当前目录干扰，请在项目外使用 `--cwd` 测试。需要别名时直接补充 `tags`。

### 控制读取量

私人目录的 `config.toml` 默认值如下。

```toml
schema = 1
max_hits = 5
max_chars = 1200
```

`max_hits` 限制单次查询返回条数，`max_chars` 限制单次 `show` 输出的正文字符数。建议使用正整数。字符数与模型 Token 数不同，工具调用和实际项目材料也占上下文。通常先看标题，再读最相关的 1–3 张卡。没有索引时脚本会扫描卡片，已有索引时优先使用缓存。

<a id="history"></a>
## 7. 首次整理历史与后续增量更新

历史整理是可选操作。安装后可以直接从空库开始。若希望整理过去的工作，可以先限定范围。

> 使用 ContextDock 只读回顾最近两周可访问的 Codex 会话。按独立项目合并重复记录，列出已确认决定、待核实项和候选经验，先不要写入。

确认范围后再要求保存。Codex 需要有相应的历史读取和私人目录写入权限。不要将模型过去的建议当成用户确认，也不要把历史操作授权延续到新任务。

**高级用法**。由 Codex 或你提供会话清单，使用 UTF-8 JSON 对象，键为会话编号，值为 `updatedAt` 的秒级时间戳。以下仅展示格式。

```json
{"demo-a": 1700000000, "demo-b": 1700000100}
```

将清单存入私人目录 `.state/current.json` 后，在已设置 `$privateDir` 和 `$tool` 的窗口运行：

```powershell
python $tool pending (Join-Path $privateDir '.state/current.json')
```

缺少 `.state/history.json` 时，当前清单的全部编号都会返回。`pending` 不会下载历史、分析聊天、写卡或推进检查点。完成核实和保存后，只更新 `history.json` 中已成功处理的键。失败、跳过或未读完的会话留到下次处理。不要用不完整的当前清单覆盖原进度。

<a id="privacy"></a>
## 8. 隐私、备份与发布

1. **分开存放。** 公开框架只放通用代码、模板和虚构示例。安装副本含本机路径，不能直接复制进公开仓库。
2. **控制读取范围。** 本地查询脚本不调用模型或联网，但交给 Codex 的内容会进入当前模型上下文。不要在卡片中保存密钥、密码、完整聊天或无关第三方信息。
3. **单独备份。** 私人 Git 可用于版本回退。若自行启用，先在私人库的 `.gitignore` 排除 `.state/`、`config.toml` 和本地敏感文件。逐项审阅后再提交，避免批量暂存。用 `git remote -v` 检查是否配置远程。
4. **保留恢复材料。** 在独立受控介质备份私人卡片、配置和 `.state`。同盘 Git 无法应对整盘损坏。恢复到另一台设备时应重新安装并校正路径，不能直接套用旧安装清单。
5. **公开前复核。** 审阅全部跟踪文件、历史提交、作者身份、截图及文档元数据，确认许可证和授权。停用、归档或删除当前文件不会擦除 Git 历史。

<a id="remove"></a>
## 9. 升级、迁移与卸载

先备份私人资料。在旧框架根目录打开 PowerShell。下面从已安装副本读取实际私人路径，确认显示正确后再执行卸载。

```powershell
$pointer = Join-Path $HOME '.agents/skills/contextdock/home.local.json'
$privateDir = Get-Content -Raw -Encoding UTF8 $pointer | ConvertFrom-Json
$privateDir
```

```powershell
python scripts/install.py "$privateDir" --uninstall
```

卸载会移除受管规则段、匹配安装清单的技能文件及清单自身。其他全局规则、私人资料和框架源码保留。关闭并重新打开 Codex 会话以刷新。

- **升级框架**。先卸载旧副本，再切换到新版框架根目录，执行 `python scripts/install.py "$privateDir"`。只更新框架源码不会同步已安装的技能。已有配置会保留，应对照新模板检查差异。
- **移动私人目录**。先从旧位置正常卸载，再移动私人库并使用新绝对路径安装。重建索引，检查项目根目录。只移动一个实际项目时无需重装。
- **只想暂停一次**。直接告诉 Codex 本次跳过工作台即可。无需卸载。

<a id="help"></a>
## 10. 故障排查

| 现象 | 排查办法 |
|---|---|
| 找不到技能 | 确认已安装，重开会话，检查用户技能目录、全局规则及项目指令。试着明确调用 `$contextdock` |
| `Existing rules or skill conflict` | 检查同名技能、已有受管标记及 `AGENTS.override.md`。先核对归属，不要直接删文件 |
| `Private store unavailable` | 检查私人目录权限、`config.toml` 和 `home.local.json`。从源码运行时传入 `--home` |
| 查询没有结果 | 检查工作目录、完整标签、`status` 和索引。刚装好的空库没有默认项目 |
| 明明是其他项目却被命中 | 查看当前路径是否属于该卡的 `root`，换到项目外用纯标签再查 |
| `Unknown or inactive record` | 使用查询返回的相对路径，检查是否过期、停用、归档或尚未刷新 |
| `check` 报 `digest`、`root` 或 `missing root` | 分别核对正文重复、路径重复和目录是否迁移或离线。先确认再合并 |
| 建索引报 TOML 或拆分错误 | 检查文件是否为 UTF-8，有没有两行独立的 `+++`，标题、标签、状态是否完整 |
| 终端中文乱码 | 检查终端是否按 UTF-8 解码。脚本使用 UTF-8 输出 |
| 卸载提示安装内容变化 | 比较 `.state/installation.json`、全局规则备份和已安装副本，保留个人改动，再处理差异。不要强制覆盖整个 AGENTS.md |

维护者可在框架根目录运行 `python -m unittest discover -s tests -v` 检查安装回退、检索范围、候选隔离和增量比较。单元测试不能保证每个会话都自动调用技能。
