---
title: "PR 自我审查"
slug: pr-self-review-cn
category: Review
trigger: 手动
author: loops!
official: ✅ 是
views: 1982
installs: 1820
tags: [review, pr, quality]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/pr-self-review](https://loops.elorm.xyz/loops/pr-self-review)

## 描述

像高级审查者一样审查自己的 diff，修复问题，在进行三次审查通过后再打开 PR。

## 目标

当前 diff 完成三次干净的自我审查

## 统计

- **触发方式：** 手动
- **最大迭代：** 3
- **检查命令：** `git diff main...HEAD`
- **退出条件：** 三次审查通过，无严重发现

## 步骤

### 1. 审查 diff

审查当前分支 diff。列出 bug、边界情况、命名问题和缺失的测试。

### 2. 处理发现

用最小范围修复审查中最严重的发现。

### 3. 重新审查

审查更新后的 diff 并确认之前的发现已解决。


## 启动 Prompt

```
启动 "PR 自我审查" 循环。

目标：当前 diff 完成三次干净的自我审查
最大迭代：3
迭代间命令：git diff main...HEAD
退出条件：三次审查通过，无严重发现

步骤 1：像高级审查者一样审查 diff。修复发现，然后重新审查。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题

## 兼容 Agent

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/pr-self-review](https://loops.elorm.xyz/loops/pr-self-review)
