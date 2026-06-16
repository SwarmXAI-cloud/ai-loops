---
title: "规范优先发布"
slug: spec-first-ship-cn
category: Planning
trigger: 手动
author: loops!
official: ✅ 是
views: 2028
installs: 1234
tags: [planning, spec, requirements]
agents: [Claude Code, Cursor, Codex]
---

## 来源
[https://loops.elorm.xyz/loops/spec-first-ship](https://loops.elorm.xyz/loops/spec-first-ship)

## 描述

从书面的 spec.md 检查清单实现——每次迭代完成一个未勾选的需求并验证。

## 目标

spec.md 中的每个需求都已实现并勾选

## 统计

- **触发方式：** 手动
- **最大迭代：** 15
- **检查命令：** `npm test`
- **退出条件：** spec.md 没有未勾选的需求

## 步骤

### 1. 读取规范

读取 spec.md。选择第一个未检查的需求。

### 2. 实现需求

用测试实现该单个需求。

### 3. 验证

运行规范中列出的测试和手动检查。
```bash
npm test
```


## 启动 Prompt

```
启动 "规范优先发布" 循环。

目标：spec.md 中的每个需求都已实现并勾选
最大迭代：15
迭代间命令：npm test
退出条件：spec.md 没有未勾选的需求

步骤 1：读取 spec.md，实现第一个未检查项，验证，标记 [x]，停止本次迭代。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor, Codex

---

> 来源: [https://loops.elorm.xyz/loops/spec-first-ship](https://loops.elorm.xyz/loops/spec-first-ship)
