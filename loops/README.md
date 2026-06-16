# Agent Loops 集合

> 来源: [loops!](https://loops.elorm.xyz/loops) — 预构建的 AI Agent 循环工作流集合

共 **40 个 loops**，覆盖 **15 个分类**。每个 loop 包含英文版 (`.md`) 和中文版 (`-CN.md`)。

## 分类索引

| 分类 | 数量 | 说明 |
|------|------|------|
| [API](./API/) | 2 | OpenAPI 规范同步与契约测试 |
| [Automation](./Automation/) | 2 | 自动化循环（护栏学习、Ralph 故事执行器） |
| [CI](./CI/) | 5 | 持续集成相关工作流 |
| [Database](./Database/) | 1 | 数据库迁移 |
| [Debugging](./Debugging/) | 2 | 调试循环（反思调试、调查脚本） |
| [DevOps](./DevOps/) | 2 | DevOps 操作（冒烟测试、部署验证） |
| [Docs](./Docs/) | 1 | 文档同步 |
| [Git](./Git/) | 1 | 合并冲突解决 |
| [Maintenance](./Maintenance/) | 5 | 维护工作流（依赖升级、审计、清理） |
| [Performance](./Performance/) | 1 | 性能预算 |
| [Planning](./Planning/) | 1 | 规范优先开发 |
| [Quality](./Quality/) | 1 | 无障碍审计 |
| [Review](./Review/) | 2 | 代码审查（自审、去 AI 污染） |
| [Security](./Security/) | 1 | npm 安全审计修复 |
| [Testing](./Testing/) | 13 | 各种测试循环 |

## 全部 Loops 一览

### API
- [OpenAPI Sync Until Valid](./API/openapi-sync-until-valid.md) / [中文](./API/openapi-sync-until-valid-CN.md) — 保持 OpenAPI 规范与路由同步
- [API Contract Until Match](./API/api-contract-until-match.md) / [中文](./API/api-contract-until-match-CN.md) — API 响应与契约匹配

### Automation
- [Guardrails Learning Loop](./Automation/guardrails-learning-loop.md) / [中文](./Automation/guardrails-learning-loop-CN.md) — 护栏学习机制
- [Ralph Story Executor](./Automation/ralph-story-executor.md) / [中文](./Automation/ralph-story-executor-CN.md) — Ralph 故事执行器

### CI
- [Ship PR Until Green](./CI/ship-pr-until-green.md) / [中文](./CI/ship-pr-until-green-CN.md) — PR 直到变绿再发布
- [CI Failure Watcher](./CI/ci-failure-watcher.md) / [中文](./CI/ci-failure-watcher-CN.md) — CI 失败监视器
- [PR Watch Loop](./CI/pr-watch-loop.md) / [中文](./CI/pr-watch-loop-CN.md) — PR 监视循环
- [PR Babysitter](./CI/pr-babysitter.md) / [中文](./CI/pr-babysitter-CN.md) — PR 保姆
- [Fix CI Until Green](./CI/fix-ci-until-green.md) / [中文](./CI/fix-ci-until-green-CN.md) — 修复 CI 直到变绿

### Database
- [Migration Until Applied](./Database/migration-until-applied.md) / [中文](./Database/migration-until-applied-CN.md) — 数据库迁移直到应用

### Debugging
- [Reflexion Debug Loop](./Debugging/reflexion-debug-loop.md) / [中文](./Debugging/reflexion-debug-loop-CN.md) — 反思调试循环
- [Investigation Script Loop](./Debugging/investigation-script-loop.md) / [中文](./Debugging/investigation-script-loop-CN.md) — 调查脚本循环

### DevOps
- [Staging Smoke Test](./DevOps/staging-smoke-test.md) / [中文](./DevOps/staging-smoke-test-CN.md) — 预发布冒烟测试
- [Deploy Verification Loop](./DevOps/deploy-verification-loop.md) / [中文](./DevOps/deploy-verification-loop-CN.md) — 部署验证循环

### Docs
- [Changelog Sync After Ship](./Docs/changelog-sync-after-ship.md) / [中文](./Docs/changelog-sync-after-ship-CN.md) — 发布后更新日志同步
- [Docs Sync After Edits](./Maintenance/docs-sync-after-edits.md) / [中文](./Maintenance/docs-sync-after-edits-CN.md) — 编辑后文档同步

### Git
- [Merge Conflict Resolver](./Git/merge-conflict-resolver.md) / [中文](./Git/merge-conflict-resolver-CN.md) — 合并冲突解决器

### Maintenance
- [Docs Sync After Edits](./Maintenance/docs-sync-after-edits.md) / [中文](./Maintenance/docs-sync-after-edits-CN.md)
- [Dependency Upgrade One-by-One](./Maintenance/dependency-upgrade-one-by-one.md) / [中文](./Maintenance/dependency-upgrade-one-by-one-CN.md)
- [Dependency Audit Weekly](./Maintenance/dependency-audit-weekly.md) / [中文](./Maintenance/dependency-audit-weekly-CN.md)
- [Security Audit Weekly](./Maintenance/security-audit-weekly.md) / [中文](./Maintenance/security-audit-weekly-CN.md)
- [Knip Until Clean](./Maintenance/knip-until-clean.md) / [中文](./Maintenance/knip-until-clean-CN.md)

### Performance
- [Bundle Size Budget](./Performance/bundle-size-budget.md) / [中文](./Performance/bundle-size-budget-CN.md) — 包大小预算

### Planning
- [Spec-First Ship](./Planning/spec-first-ship.md) / [中文](./Planning/spec-first-ship-CN.md) — 规范优先发布

### Quality
- [A11y Audit Until Clean](./Quality/a11y-audit-until-clean.md) / [中文](./Quality/a11y-audit-until-clean-CN.md) — 无障碍审计直到干净

### Review
- [PR Self-Review](./Review/pr-self-review.md) / [中文](./Review/pr-self-review-CN.md) — PR 自我审查
- [De-Sloppify Pass](./Review/de-sloppify-pass.md) / [中文](./Review/de-sloppify-pass-CN.md) — 去 AI 污染检查

### Security
- [npm Audit Fix Loop](./Security/npm-audit-fix-loop.md) / [中文](./Security/npm-audit-fix-loop-CN.md) — npm 审计修复循环

### Testing
- [Flaky Test Triage](./Testing/flaky-test-triage.md) / [中文](./Testing/flaky-test-triage-CN.md)
- [Pre-Commit Guard](./Testing/pre-commit-guard.md) / [中文](./Testing/pre-commit-guard-CN.md)
- [Post-Merge Regression Guard](./Testing/post-merge-regression-guard.md) / [中文](./Testing/post-merge-regression-guard-CN.md)
- [Post-Edit Test Guard](./Testing/post-edit-test-guard.md) / [中文](./Testing/post-edit-test-guard-CN.md)
- [Test Until Green](./Testing/test-until-green.md) / [中文](./Testing/test-until-green-CN.md)
- [Coverage Until Threshold](./Testing/coverage-until-threshold.md) / [中文](./Testing/coverage-until-threshold-CN.md)
- [Autoloop TDD](./Testing/autoloop-tdd.md) / [中文](./Testing/autoloop-tdd-CN.md)
- [Lint and Typecheck Fix](./Testing/lint-typecheck-fix.md) / [中文](./Testing/lint-typecheck-fix-CN.md)
- [Format Until Clean](./Testing/format-until-clean.md) / [中文](./Testing/format-until-clean-CN.md)
- [Build Until Green](./Testing/build-until-green.md) / [中文](./Testing/build-until-green-CN.md)
- [E2E Until Green](./Testing/e2e-until-green.md) / [中文](./Testing/e2e-until-green-CN.md)
- [Visual Regression Until Match](./Testing/visual-regression-until-match.md) / [中文](./Testing/visual-regression-until-match-CN.md)
- [Independent Verifier Pass](./Testing/independent-verifier-pass.md) / [中文](./Testing/independent-verifier-pass-CN.md)

---

> 数据来源: [loops!](https://loops.elorm.xyz/loops) | Built by [elorm](https://elorm.xyz)
