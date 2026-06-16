---
title: "Lint 和类型检查修复"
slug: lint-typecheck-fix-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1727
installs: 1897
tags: [lint, typescript, quality]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/lint-typecheck-fix](https://loops.elorm.xyz/loops/lint-typecheck-fix)

## 描述

运行 lint 和类型检查，修复报告的问题，循环直到代码库干净。

## 目标

lint 和类型检查干净

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npm run lint && npx tsc --noEmit`
- **退出条件：** 两个命令都退出码为 0

## 步骤

### 1. 运行 lint 和类型检查

运行 lint 和 TypeScript 检查。
```bash
npm run lint && npx tsc --noEmit
```

### 2. 修复问题

用最小变更修复 lint 和类型错误。


## 启动 Prompt

```
启动 "Lint 和类型检查修复" 循环。

目标：lint 和类型检查干净
最大迭代：8
迭代间命令：npm run lint && npx tsc --noEmit
退出条件：两个命令都退出码为 0

步骤 1：运行 lint 和类型检查。用最小 diff 修复报告的问题，然后重复。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor

---

> 来源: [https://loops.elorm.xyz/loops/lint-typecheck-fix](https://loops.elorm.xyz/loops/lint-typecheck-fix)
