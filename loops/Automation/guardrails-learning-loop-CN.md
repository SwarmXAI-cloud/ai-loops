---
title: "护栏学习循环"
slug: guardrails-learning-loop-cn
category: Automation
trigger: 手动
author: loops!
official: ✅ 是
views: 2070
installs: 1713
tags: [ralph, guardrails, learning]
agents: [Cursor, Claude Code, Codex]
---

## 来源
[https://loops.elorm.xyz/loops/guardrails-learning-loop](https://loops.elorm.xyz/loops/guardrails-learning-loop)

## 描述

当检查以相同方式失败两次时，将护栏标志追加到 .ralph/guardrails.md，使下一次迭代避免重复。

## 目标

测试和 lint 通过，不重复之前的失败模式

## 统计

- **触发方式：** 手动
- **最大迭代：** 12
- **检查命令：** `npm test && npm run lint`
- **退出条件：** 所有检查通过

## 步骤

### 1. 读取护栏

在任何工作前读取 .ralph/guardrails.md。将每个标志视为硬约束。

### 2. 运行检查

运行项目的反向压力命令。
```bash
npm test && npm run lint
```

### 3. 记录失败标志

如果之前发生过相同错误，将简洁标志追加到 guardrails.md。

### 4. 用护栏修复

应用尊重所有护栏标志的修复。


## 启动 Prompt

```
启动 "护栏学习循环" 循环。

目标：测试和 lint 通过，不重复之前的失败模式
最大迭代：12
迭代间命令：npm test && npm run lint
退出条件：所有检查通过

步骤 1：读取 .ralph/guardrails.md，运行检查，如果失败重复，在修复前添加标志。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code, Codex

---

> 来源: [https://loops.elorm.xyz/loops/guardrails-learning-loop](https://loops.elorm.xyz/loops/guardrails-learning-loop)
