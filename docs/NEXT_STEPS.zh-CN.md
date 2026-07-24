# 后续继续清单

更新时间：2026-07-24

## 当前状态

- Skill 名称：`contribute-to-open-source`
- 本地仓库：`D:\contribute-to-open-source`
- 默认分支：`main`
- Skill 已安装到：`C:\Users\20998\.codex\skills\contribute-to-open-source`
- 单元测试：29 项全部通过
- 官方 Skill 校验：`Skill is valid!`
- 计划公开仓库：`https://github.com/LHYintheCode/contribute-to-open-source`
- 当前没有配置 GitHub 远端，也没有创建或推送公开仓库

本地 Skill 已经可以使用。可在新对话中这样触发：

```text
Use $contribute-to-open-source to help me contribute to
https://github.com/<owner>/<repository>.
```

## 必须完成：公开发布

公开操作必须先展示准确预览，并由用户明确确认。确认前不要执行
`gh repo create`、`git push` 或其他会改变 GitHub 状态的命令。

### 1. 检查本地状态

```powershell
Set-Location D:\contribute-to-open-source
git status --short --branch
git log -1 --oneline
git remote -v
```

预期：位于 `main`，工作区干净，尚无远端。

### 2. 再次验证

```powershell
python -m unittest discover -s tests -v

$validator = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-creator\scripts\quick_validate.py'
python $validator skills\contribute-to-open-source
```

预期：29 项测试通过，校验输出 `Skill is valid!`。

### 3. 展示发布预览并等待确认

预览至少要包含：

- GitHub 所有者：`LHYintheCode`
- 仓库名：`contribute-to-open-source`
- 可见性：Public
- 本地来源：`D:\contribute-to-open-source`
- 推送分支：`main`
- 将要发布的最新提交
- 不创建 tag，不创建 GitHub Release

只有用户明确回复同意该预览后，才进入下一步。

### 4. 创建并推送公开仓库

```powershell
Set-Location D:\contribute-to-open-source
gh repo create LHYintheCode/contribute-to-open-source --public --source . --remote origin --push
```

这是外部写操作，只能在获得明确确认后执行。

### 5. 验证公开仓库与 CI

```powershell
gh repo view LHYintheCode/contribute-to-open-source --json nameWithOwner,visibility,url,defaultBranchRef
gh run list --repo LHYintheCode/contribute-to-open-source --workflow Test --limit 5
```

如果最新工作流仍在运行：

```powershell
gh run watch <run-id> --repo LHYintheCode/contribute-to-open-source
```

发布完成的判断标准：

- 仓库可以公开访问
- 默认分支为 `main`
- GitHub Actions 的 `Test` 工作流通过
- README、LICENSE、Skill 文件和测试均已出现在公开仓库

## 可选优化：不阻塞首次发布

以下事项不是 Skill 可用或首次开源的前提，可在真实使用后按需改进：

- 将安装流程改成只复制 Git 跟踪文件的“清单式安装”，避免复制缓存文件。
- 增加 Linux/macOS 的原生命令示例；当前主要示例面向 PowerShell。
- 根据其他项目的实际贡献经历补充新的回放案例。
- 在有稳定版本需求后再创建 tag 和 GitHub Release。
- 发布后从公开仓库重新安装一次，并比较源码与安装目录的文件哈希。

## 重要边界

- 不把 issue 作者的同意写成维护者批准。
- 评论、fork、push、PR、review 回复、重新运行 CI 和删除远端分支前，都要展示准确预览并得到明确确认。
- 遇到安全漏洞、破坏性改动、重大重构、许可证不明、多人竞争认领或明显扩展范围时暂停并请用户决定。
- 不在命令输出或记录中暴露 token、带凭据的远端 URL 或其他秘密。
