---
title: "调查脚本循环"
slug: investigation-script-loop-cn
category: Debugging
trigger: 手动
author: loops!
official: ✅ 是
views: 1518
installs: 1029
tags: [debugging, repro, scripts]
agents: [Cursor, Claude Code, Codex]
---

## 来源
[https://loops.elorm.xyz/loops/investigation-script-loop](https://loops.elorm.xyz/loops/investigation-script-loop)

## 描述

编写一个小型一次性脚本来重现 bug，运行它，读取输出，迭代直到根本原因被证明。

## 目标

用最小重现脚本证明根本原因

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `node scripts/investigate.mjs`
- **退出条件：** 脚本输出演示根本原因

## 步骤

### 1. 编写探查脚本

创建一个约 20 行的脚本来重现 bug。

### 2. 运行并读取

执行脚本并捕获 stdout/stderr。

### 3. 调整假设

基于输出更新脚本或笔记。


## 启动 Prompt

```
启动 "调查脚本循环" 循环。

目标：用最小重现脚本证明根本原因
最大迭代：8
迭代间命令：node scripts/investigate.mjs
退出条件：脚本输出演示根本原因

步骤 1：编写一个小型一次性脚本来重现问题。运行它并根据输出内容进行迭代。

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

> 来源: [https://loops.elorm.xyz/loops/investigation-script-loop](https://loops.elorm.xyz/loops/investigation-script-loop)
