# ContextDock

本地优先的 Codex 项目接续与个人经验管理工具。需要 Python 3.11+。不附带用户数据。当前为本地试用版，公开发行前需决定许可证并完成审查。

**[完整中文使用手册](docs/guide.md)** · [日常使用](docs/guide.md#daily) · [命令速查](docs/guide.md#cli) · [升级与卸载](docs/guide.md#remove) · [English](README_EN.md)

## 快速试用

在框架根目录执行以下命令，使用虚构记录，不修改全局规则。

    python skills/contextdock/scripts/contextdock.py lookup demo --home examples/demo-workspace
    python -m unittest discover -s tests

## 安装和退出

    python scripts/install.py <单独的私人目录>
    python scripts/install.py <同一私人目录> --uninstall

安装会复制用户级技能并在全局 AGENTS.md 追加可识别段落。原文件备份与安装清单在私人目录 .state。重开会话后使用 $contextdock。卸载保留私人资料，遇到安装内容被编辑时停止。升级先卸载旧副本再安装。私人仓库应单独管理，排除 .state 和 config.toml。

设计受到 [AI Workbench](https://github.com/AIPanda0222/ai-workbench) 按需读取与项目接续方法启发。
