---
title: "发布后更新日志同步"
slug: changelog-sync-after-ship-cn
category: Docs
trigger: 手动
author: loops!
official: ✅ 是
views: 1369
installs: 1597
tags: [docs, changelog, release]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/changelog-sync-after-ship](https://loops.elorm.xyz/loops/changelog-sync-after-ship)

## 描述

发布功能后，循环直到 CHANGELOG.md 有面向用户的条目并反映约定式提交。

## 目标

CHANGELOG.md 有此版本准确的 [Unreleased] 条目

## 统计

- **触发方式：** 手动
- **最大迭代：** 3
- **检查命令：** `git log -5 --oneline`
- **退出条件：** 更新日志涵盖所有用户可见的变更

## 步骤

### 1. 自上次标签以来的差异

列出自上次发布标签以来的提交。
```bash
git log $(git describe --tags --abbrev=0 2>/dev/null || echo HEAD~20)..HEAD --oneline
```

### 2. 编写更新日志条目

在 [Unreleased] 下添加 Keep-a-Changelog 条目。

### 3. 验证格式

确认 CHANGELOG 符合项目格式。


## 启动 Prompt

```
启动 "发布后更新日志同步" 循环。

目标：CHANGELOG.md 有此次发布的准确 [Unreleased] 条目
最大迭代：3
迭代间命令：git log -5 --oneline
退出条件：更新日志涵盖所有用户可见的变更

步骤 1：审查最近的提交，为用户可见变更编写 Keep-a-Changelog 条目，验证完整性。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/changelog-sync-after-ship](https://loops.elorm.xyz/loops/changelog-sync-after-ship)
