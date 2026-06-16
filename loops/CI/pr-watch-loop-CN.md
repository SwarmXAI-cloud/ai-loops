---
title: "PR 监视循环"
slug: pr-watch-loop-cn
category: CI
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1639
installs: 1444
tags: [ci, pr, watch, codex]
agents: [Codex, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/pr-watch-loop](https://loops.elorm.xyz/loops/pr-watch-loop)

## 描述

每 15 分钟轮询标记为 codex-watch 的开放 PR，审查活动，标记回归或过时线程。

## 目标

保持 codex-watch PR 健康无阻塞

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** N/A
- **检查命令：** `gh pr list --label codex-watch --json number,title,state,statusCheckRollup`
- **退出条件：** 每个被监视的 PR 都交付了状态报告

## 步骤

### 1. 列出监视的 PR

列出带有 codex-watch 标签的开放 PR。
```bash
gh pr list --label codex-watch --json number,title,state,statusCheckRollup
```

### 2. 检查 CI 和审查

对每个监视的 PR，检查失败检查、未解决的审查评论。

### 3. 报告或行动

发布简短状态更新。修复琐碎的 CI 失败或通知作者。


## 启动 Prompt

```
/loop 15m 启动 "PR 监视循环" 循环。

目标：保持 codex-watch PR 健康无阻塞
迭代间命令：gh pr list --label codex-watch --json number,title,state,statusCheckRollup
退出条件：每个被监视的 PR 都交付了状态报告

步骤 1：列出 codex-watch PR，检查 CI 和审查，报告或修复琐碎阻塞问题。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Codex, Cursor
- **全部：** Codex, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/pr-watch-loop](https://loops.elorm.xyz/loops/pr-watch-loop)
