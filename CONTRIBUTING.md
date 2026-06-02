# CONTRIBUTING

> 适用于课堂“Fork + PR”模式。默认语言 Python，可按需调整。

## 工作流
1. **Fork** 上游仓库；在你自己的 Fork 上开发。
2. **克隆**你的 Fork：`git clone https://github.com/<you>/course-project-2025.git`
3. **添加上游**：`git remote add upstream https://github.com/<org-or-owner>/course-project-2025.git`
4. **同步**：`git fetch upstream && git checkout main && git merge upstream/main`（或 `rebase`）。
5. **分支**：从上游 `main` 开新分支：
   - 作业分支：`assignmentNN/<username>`（如 `assignment01/alice`）
   - 功能分支：`feature/<short-desc>`
   - 修复分支：`fix/<issue-number>`
6. **提交信息规范（Conventional Commits）**：
   - `feat(scope): summary`，如 `feat(assignment01): add alice solution`
   - `fix, chore, docs, test, refactor, perf` 等。
7. **目录规范**
   - 每次作业：`assignmentNN/submissions/<username>/...`
   - `NN` 为两位数字（01, 02, ...）；`<username>`：字母/数字/`-`/`_`。
8. **代码风格与测试**
   - Python：建议 `black`/`flake8`，必须通过 `pytest`。
   - 如提供输入输出样例，请编写相应单元测试。
9. **Pull Request**
   - 目标分支：`upstream/main`
   - 填写 PR 模板，勾选清单。
   - CI 必须通过；需至少 1 名 Reviewer 通过。
   - 需逐条回复 Review 评论。

## 代码安全
- 不要提交密钥/Token/隐私数据。
- CI 执行脚本需避免危险操作。

## 行为准则
- 尊重同行；拒绝骚扰；遵守课堂与平台规则。
