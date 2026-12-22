# 复现 GIF · 确认一条个人偏好

在框架根目录启动 **PowerShell 7**，确保有 Python 3.11+。以下命令只对虚构示例的临时副本做修改。`dock` 是此窗口中定义的查询快捷方式。回放根据真实命令和标准输出生成，调整了打字与停留时间。

## 1. 准备独立副本

```powershell
$tool = (Resolve-Path 'skills/contextdock/scripts/contextdock.py').Path
$store = Join-Path ([IO.Path]::GetTempPath()) ('contextdock-demo-' + [guid]::NewGuid())
Copy-Item 'examples/demo-workspace' $store -Recurse
$card = Join-Path $store 'profile/learning.md'
$draft = Get-Content -Raw -Encoding utf8 $card
function dock { python $tool @args --home $store }
```

## 2. 验证候选隔离

```powershell
dock lookup 学习
dock candidates 学习
```

第一条查询没有匹配项。第二条返回 `profile/learning.md 我的学习偏好`。打开卡片看一下规则和例外。决定是否采纳时，关键在于它是否应该跨任务复用。

## 3. 模拟用户确认

以下替换仅针对示例卡。真实偏好需本人确认后再更改卡头的 `status`。

```powershell
$draft.Replace('candidate', 'active') | Set-Content $card
dock reindex
```

预期输出为 `7 records []`。数字包括候选卡和有效卡。空列表表示未发现工具支持检查的重复项或缺失目录。

## 4. 从别的目录取回

```powershell
Push-Location ([IO.Path]::GetTempPath())
try {
    dock lookup 学习
    dock show profile/learning.md
} finally {
    Pop-Location
}
```

返回的记录里应包含“一次一道题”的做法，以及查定义时直接回答的例外。这里靠标签命中，未用项目路径绑定。

脚本只管查找。Codex 会在读到记录后结合当前要求决定如何带练。用 `$store` 查看临时副本位置，演示结束后可以在文件管理器中删除该副本。不要把演示路径和私人库混用。

[回到首页](../README.md) · [查看完整手册](guide.md)
