---
title: "PR 保姆"
slug: pr-babysitter-cn
category: CI
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1185
installs: 1778
tags: [pr, github, ci, boris-cherny]
agents: [Codex, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/pr-babysitter](https://loops.elorm.xyz/loops/pr-babysitter)

## 描述

每 15 分钟检查带有监视标签的开放 PR：提醒审查者、修复 CI、落后 main 则 rebase。

## 目标

标记为 codex-watch 的开放 PR 健康（CI 绿色、已 rebase、不陈旧）

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** 20
- **检查命令：** `gh pr list --label "codex-watch"`
- **退出条件：** 每个被监视的 PR 是绿色且最新的，或已升级

## 步骤

### 1. 列出监视的 PR

列出带有监视标签的开放 PR。
```bash
gh pr list --label "codex-watch" --json number,title,mergeable,statusCheckRollup
```

### 2. 分类每个 PR

对每个 PR：如果 CI 失败，修复一次；如果落后 main，rebase。

### 3. 上报阻塞问题

在需要产品决策的合并冲突时停止。


## 启动 Prompt

```
/loop 15m 启动 "PR 保姆" 循环。

目标：标记为 codex-watch 的开放 PR 健康（CI 绿色、已 rebase、不陈旧）
最大迭代：20
迭代间命令：gh pr list --label "codex-watch"
退出条件：每个被监视的 PR 是绿色且最新的，或已升级

步骤 1：列出监视的 PR。修复 CI 一次，落后则 rebase，陈旧则评论。升级重复失败。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Codex, Cursor
- **全部：** Codex, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/pr-babysitter](https://loops.elorm.xyz/loops/pr-babysitter)
