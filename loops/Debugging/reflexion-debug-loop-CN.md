---
title: "反思调试循环"
slug: reflexion-debug-loop-cn
category: Debugging
trigger: 手动
author: loops!
official: ✅ 是
views: 1340
installs: 1198
tags: [debugging, reflexion, memory]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/reflexion-debug-loop](https://loops.elorm.xyz/loops/reflexion-debug-loop)

## 描述

在每次失败的重现尝试后，将简短反思写入磁盘，然后带着该记忆重试——避免重复相同的错误修复。

## 目标

失败的测试或重现通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npm test -- --testNamePattern=<failing-test>`
- **退出条件：** 重现测试退出码为 0

## 步骤

### 1. 重现 bug

运行最小重现步骤或失败测试。
```bash
npm test -- --testNamePattern=<failing-test>
```

### 2. 反思失败

附加到 .loops/reflexion.md：你尝试了什么，什么失败了。

### 3. 应用针对性修复

读取 reflexion.md。应用与之前尝试不同的修复。


## 启动 Prompt

```
启动 "反思调试循环" 循环。

目标：失败的测试或重现通过
最大迭代：8
迭代间命令：npm test -- --testNamePattern=<failing-test>
退出条件：重现测试退出码为 0

步骤 1：重现 bug。如果失败，在尝试新修复前将反思追加到 .loops/reflexion.md。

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

> 来源: [https://loops.elorm.xyz/loops/reflexion-debug-loop](https://loops.elorm.xyz/loops/reflexion-debug-loop)
