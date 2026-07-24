# Contribute to Open Source

[English](README.md)

这是一个引导个人安全参与 GitHub 开源项目的 Agent Skill：理解项目、选择并领取
Issue、准备 Fork 和本地分支、完成小范围实现与测试、提交 Pull Request、跟进
CI/Review，最后确认合并与清理。

## 安全边界

在选定 Issue 范围内，只读检查和本地工作可以自动进行。任何代表用户公开身份的
动作，都必须先展示准确预览并取得明确确认，包括评论、公开 Fork、用于发布的
Commit、Push、Pull Request、Review 回复、状态修改、重跑 CI 和删除分支。

Skill 会区分维护者、GitHub 正式 Assignee、Issue 报告者和普通贡献者。报告者表示
支持，并不等同于维护者批准。

## 适用范围

- Bug 修复和回归测试
- 文档修正
- 小型、边界清楚的功能
- 常规维护

遇到疑似安全漏洞、破坏性改动、大型重构、许可证不明确、重复开发或范围显著扩大
时，工作流会停止并请求用户决定。

## 在 Codex 中安装

请在准备存放克隆仓库的父目录运行以下命令。克隆后先进入仓库根目录，再使用相对
路径：

```powershell
git clone https://github.com/LHYintheCode/contribute-to-open-source.git
Set-Location .\contribute-to-open-source

$source = Join-Path (Get-Location) 'skills\contribute-to-open-source'
$destination = Join-Path $env:USERPROFILE '.codex\skills\contribute-to-open-source'

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
  throw "找不到 Skill 源目录：$source"
}
if (Test-Path -LiteralPath $destination) {
  throw '安装已存在；请使用下方更新步骤。'
}

try {
  Copy-Item -Recurse -LiteralPath $source -Destination $destination -ErrorAction Stop
} catch {
  if (Test-Path -LiteralPath $destination) {
    Remove-Item -Recurse -Force -LiteralPath $destination -ErrorAction Stop
  }
  throw
}
```

安装目标已存在时会停止，不会把新副本嵌套到已有目录中。复制前已经确认不存在该
目标，因此失败清理只会操作本次尝试创建的准确目标路径。安装完成后重启 Codex。

## 更新已有 Codex 安装

在仓库根目录先拉取最新版本，再通过带时间戳的备份替换已安装副本：

```powershell
git pull

$source = Join-Path (Get-Location) 'skills\contribute-to-open-source'
$destination = Join-Path $env:USERPROFILE '.codex\skills\contribute-to-open-source'

if (-not (Test-Path -LiteralPath $source -PathType Container)) {
  throw "找不到 Skill 源目录：$source"
}
if (-not (Test-Path -LiteralPath $destination -PathType Container)) {
  throw "找不到已有安装：$destination"
}

$backupRoot = Join-Path $env:USERPROFILE '.codex\skill-backups'
New-Item -ItemType Directory -Force -Path $backupRoot -ErrorAction Stop | Out-Null
$backup = Join-Path $backupRoot "contribute-to-open-source-$(Get-Date -Format 'yyyyMMdd-HHmmss')"
if (Test-Path -LiteralPath $backup) {
  throw "备份路径已存在：$backup"
}

Move-Item -LiteralPath $destination -Destination $backup -ErrorAction Stop
try {
  Copy-Item -Recurse -LiteralPath $source -Destination $destination -ErrorAction Stop
} catch {
  $originalError = $_
  if (Test-Path -LiteralPath $destination) {
    Remove-Item -Recurse -Force -LiteralPath $destination -ErrorAction Stop
  }
  Move-Item -LiteralPath $backup -Destination $destination -ErrorAction Stop
  throw $originalError
}
```

备份位于 `.codex\skills` 之外，因此 Codex 不会把它发现为重复 Skill。重启 Codex
并验证新安装。新安装验证成功前请保留备份；脚本不会自动删除备份。

## 安装到其他 Agent Skill 环境

将 `skills/contribute-to-open-source` 完整复制到对应产品的 Agent Skills
目录，保留 `SKILL.md`、`agents/`、`scripts/`、`references/` 和 `assets/`，
再遵循该产品的发现或重启说明。核心决策流程可以移植，但本文提供的 PowerShell 示例
是 PowerShell 专用的。在 Linux、macOS 或其他 Shell 中，需要将其转换为等效命令，
同时保留准确预览、确认门槛和敏感信息脱敏。Codex 之外的环境可以忽略
`agents/openai.yaml` 中的产品元数据。

## 使用方式

```text
使用 $contribute-to-open-source 帮助我参与
https://github.com/Tencent/WeKnora。
```

用户负责提供目标 GitHub 仓库。Skill 可以协助评估仓库中的 Issue，但第一版不会
随机寻找其他项目。

## 工作流

1. 理解并评估项目。
2. 选择 Issue，检查 Assignee、评论和冲突 PR。
3. 预览领取评论，取得确认后再发送。
4. 根据维护者、正式 Assignee、报告者回复进行分级判断。
5. 准备 Fork、`origin`、`upstream` 和独立分支。
6. 复现问题，先补测试，再做最小实现。
7. 从定向测试逐步运行到更完整的项目检查。
8. 预览 Diff、测试证据、Commit 和 PR，再取得发布确认。
9. 跟进 CI 和 Review。
10. 分别确认 PR 合并、Issue 关闭，并在确认后清理分支。

## 环境要求

- Git
- GitHub CLI（`gh`）
- Python 3.11 或更高版本，用于可选的只读预检脚本
- PowerShell，用于本文命令示例；也可以使用正确转换后的等效 Shell

核心流程使用通用的 `git` 和 `gh`，不依赖专有 GitHub Connector。

## 验证本仓库

请从仓库根目录运行验证。单元测试是可移植基线：

```powershell
python -m unittest discover -s tests -v
$validator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator\scripts\quick_validate.py'
if (Test-Path -LiteralPath $validator) {
  python $validator skills/contribute-to-open-source
} else {
  Write-Warning '未找到 Codex Skill 验证器；单元测试仍是可移植基线。'
}
```

Codex 官方 Skill 验证器仅在本机已安装时作为可选的附加检查运行。

改进 Skill 请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

MIT
