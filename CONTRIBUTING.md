# 参与 ContextDock · Contributing

欢迎补充非编程场景、改进检索或报告安装问题。提交问题时请给出操作系统、Python 版本、复现步骤、预期和实际结果。用虚构名称重写示例，先删去账号、完整路径、密钥、截图里的个人信息及会话编号。请勿在公开 Issue 中发布敏感漏洞细节。

For bug reports, share your OS, Python version, minimal steps, expected result and observed result. Use fictional data. Never attach a real private store, installation manifest, chat export or credentials.

## 本地验证 · Local checks

Run from the source root using Python 3.11+.

```shell
python -m unittest discover -s tests -v
python skills/contextdock/scripts/contextdock.py check --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py lookup report --home examples/demo-workspace
git diff --check
```

修改行为时附上针对性测试。更新命令或卡片格式时同步修改使用手册与示例。提交前检查暂存文件及提交信息，确保没有私人资料。

Keep changes focused. Add a regression test for behavior changes, update the relevant docs and review staged files for private data.
