---
title: "Ralph 故事执行器"
slug: ralph-story-executor-cn
category: Automation
trigger: 手动
author: loops!
official: ✅ 是
views: 1335
installs: 1581
tags: [ralph, automation, prd, fresh-context]
agents: [Cursor, Claude Code, Codex]
---

## 来源
[https://loops.elorm.xyz/loops/ralph-story-executor](https://loops.elorm.xyz/loops/ralph-story-executor)

## 描述

新上下文循环：从 prd.json 中选择一个未完成的故事，实现它，运行反向压力检查，提交，在下一次迭代前更新进度。

## 目标

.ralph/prd.json 中的每个故事都有 passes: true

## 统计

- **触发方式：** 手动
- **最大迭代：** 20
- **检查命令：** `npm test && npm run lint && npm run build`
- **退出条件：** 没有故事 remaining 有 passes: false

## 步骤

### 1. 读取状态

读取 .ralph/prd.json 和 .ralph/progress.md。

### 2. 实现一个故事

以最小范围精确实现一个用户故事。

### 3. 运行反向压力

运行测试、lint 和构建命令。提交前修复失败。
```bash
npm test && npm run lint && npm run build
```

### 4. 提交并记录

用故事范围的消息提交。在 prd.json 中设置 passes: true。


## 启动 Prompt

```
启动 "Ralph 故事执行器" 循环。

目标：.ralph/prd.json 中的每个故事都有 passes: true
最大迭代：20
迭代间命令：npm test && npm run lint && npm run build
退出条件：没有故事 remaining 有 passes: false（回复 "ALL STORIES ARE COMPLETE"）

步骤 1：读取 .ralph/prd.json 和 .ralph/progress.md。选择一个未完成故事，实现它，运行反向压力检查，提交，更新 prd.json 和 progress.md，然后停止本次迭代。

自行节奏此循环。每次迭代正好一个故事。状态保存在磁盘上，而非聊天历史中。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code, Codex

---

> 来源: [https://loops.elorm.xyz/loops/ralph-story-executor](https://loops.elorm.xyz/loops/ralph-story-executor)
