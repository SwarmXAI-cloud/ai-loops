---
title: "覆盖率直到阈值"
slug: coverage-until-threshold-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1797
installs: 1859
tags: [coverage, testing, quality]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/coverage-until-threshold](https://loops.elorm.xyz/loops/coverage-until-threshold)

## 描述

添加针对性测试，直到覆盖率达到阈值（如 80%），不必要不改变生产行为。

## 目标

覆盖率满足目标阈值（默认 80%）且所有测试通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 12
- **检查命令：** `npm test -- --coverage`
- **退出条件：** 覆盖率阈值满足且测试退出码为 0

## 步骤

### 1. 测量覆盖率

启用覆盖率报告运行测试。
```bash
npm test -- --coverage
```

### 2. 添加测试

编写覆盖未覆盖分支的最小测试。

### 3. 重新测量

重新运行覆盖率并确认满足阈值。
```bash
npm test -- --coverage
```


## 启动 Prompt

```
启动 "覆盖率直到阈值" 循环。

目标：覆盖率满足目标阈值（默认 80%）且所有测试通过
最大迭代：12
迭代间命令：npm test -- --coverage
退出条件：覆盖率阈值满足且测试退出码为 0

步骤 1：运行覆盖率。为最大的未覆盖缺口添加针对性测试，然后重复。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/coverage-until-threshold](https://loops.elorm.xyz/loops/coverage-until-threshold)
