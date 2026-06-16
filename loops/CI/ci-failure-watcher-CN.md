---
title: "CI 失败监视器"
slug: ci-failure-watcher-cn
category: CI
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1806
installs: 1107
tags: [ci, github, devops]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/ci-failure-watcher](https://loops.elorm.xyz/loops/ci-failure-watcher)

## 描述

按间隔轮询 CI，在检查变红时调查失败，推送修复直到变绿。

## 目标

此分支的最新 CI 运行为绿色

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** 12
- **检查命令：** `gh run list --branch $(git branch --show-current) --limit 1`
- **退出条件：** 最新运行结论为成功

## 步骤

### 1. 检查 CI 状态

使用 gh CLI 检查当前分支的最新 CI 运行。
```bash
gh run list --branch $(git branch --show-current) --limit 1
```

### 2. 调查失败

如果 CI 失败，读取日志，识别根本原因，应用最小修复。

### 3. 本地验证

在再次推送前本地运行失败的 CI 步骤。


## 启动 Prompt

```
/loop 5m 启动 "CI 失败监视器" 循环。

目标：此分支的最新 CI 运行为绿色
最大迭代：12
迭代间命令：gh run list --branch $(git branch --show-current) --limit 1
退出条件：最新运行结论为成功

步骤 1：检查 CI 状态。如果失败，读取日志，修复根本原因，本地验证，必要时推送。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/ci-failure-watcher](https://loops.elorm.xyz/loops/ci-failure-watcher)
