---
title: "提交前守卫"
slug: pre-commit-guard-cn
category: Testing
trigger: 事件触发
author: loops!
official: ✅ 是
views: 1542
installs: 1910
tags: [hooks, testing, git, pre-commit]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/pre-commit-guard](https://loops.elorm.xyz/loops/pre-commit-guard)

## 描述

在 git commit 命令前运行测试的钩子，当测试套件为红色时阻止提交。

## 目标

在测试失败时阻止 git 提交

## 统计

- **触发方式：** 事件触发
- **最大迭代：** N/A
- **检查命令：** `npm test`
- **退出条件：** 每次提交前测试退出码为 0

## 步骤

### 1. 检测提交意图

当 git commit 命令即将运行时，暂停并先运行测试套件。

### 2. 运行测试

在允许提交前运行完整的测试套件。
```bash
npm test
```

### 3. 阻止或允许

如果测试失败，修复失败并重新运行。仅在测试通过时才允许提交。


## 启动 Prompt

```
安装并运行 "提交前守卫" 循环。

目标：在测试失败时阻止 git 提交
迭代间命令：npm test
退出条件：每次提交前测试退出码为 0

步骤 1：在任何 git 提交前，运行测试。提交前修复失败。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题
- 不要削弱、删除或跳过测试来让套件通过
- 不要用琐碎的始终通过的测试替换真实断言
- 优先修复生产代码而不是修补测试来变绿

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/pre-commit-guard](https://loops.elorm.xyz/loops/pre-commit-guard)
