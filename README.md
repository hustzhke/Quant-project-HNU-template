# Course Project 2025 (Template)

> 适用于“Fork + Pull Request”课堂/训练营的课程作业模板（Python示例）。

## 快速开始（Owner/Instructor）
1. 创建仓库（建议 `course-project-2025`）。
2. 添加/替换下方占位符（组织名、助教账号等）。
3. 在 GitHub：Settings → Branches 为 `main` 添加保护规则：
   - Require pull request before merging
   - Require at least 1 approving review
   - Require status checks to pass（CI）
   - （可选）Squash merge, Linear history, Signed commits
4. 打开 **Issues/Projects** 和 **Dependabot alerts**。

## 快速开始（Contributor/Student）
1. Fork 本仓库 → Clone 自己的 Fork。
2. `git remote add upstream https://github.com/<org-or-owner>/course-project-2025.git`
3. 从上游 `main` 建分支：`git checkout -b assignment01/<your-username> upstream/main`
4. 在 `assignment01/submissions/<your-username>/` 添加你的解答文件（例如 `solution.py`）。
5. `git commit -m "feat(assignment01): add <your-username> solution"`
6. 同步上游：`git fetch upstream && git rebase upstream/main`（或 merge）
7. Push 到你自己的 Fork 分支 → 向上游 `main` 发起 PR。
8. 确保 CI 通过并按 Review 修改。

## 目录结构（示例）
```
.
├─ README.md
├─ CONTRIBUTING.md
├─ LICENSE
├─ SECURITY.md
├─ .gitignore
├─ tools/
│  └─ validate_structure.py
├─ .github/
│  ├─ CODEOWNERS
│  ├─ labeler.yml
│  ├─ PULL_REQUEST_TEMPLATE.md
│  ├─ ISSUE_TEMPLATE/
│  │   ├─ bug_report.md
│  │   └─ question.md
│  └─ workflows/
│     ├─ ci.yml
│     └─ labeler.yml
├─ requirements.txt
└─ assignment01/
   ├─ instructions.md
   └─ submissions/
      ├─ alice/
      │  └─ solution.py
      └─ bob/
         └─ solution.py
```

## 合并策略建议
- Squash merge（课堂/多人小步 PR 场景）

## 致谢
- 本模板遵循 MIT 许可。
