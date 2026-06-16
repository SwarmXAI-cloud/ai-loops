---
title: "修复 CI 直到变绿"
slug: fix-ci-until-green-cn
category: CI
trigger: 手动
author: loops!
official: ✅ 是
views: 2048
installs: 1423
tags: [ci, github, fix]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/fix-ci-until-green](https://loops.elorm.xyz/loops/fix-ci-until-green)

## 描述

获取最新失败的 CI 运行，本地重现失败，修复它，重复直到检查通过。

## 目标

此分支的最新 CI 运行通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'`
- **退出条件：** 最新运行结论为成功

## 步骤

### 1. 获取失败运行

找到此分支上最新的失败 CI 运行。
```bash
gh run list --branch $(git branch --show-current) --status failure --limit 1
```

### 2. 本地重现

本地运行失败的 CI 步骤。

### 3. 应用修复

用最小 diff 修复根本原因。

### 4. 推送并验证

推送修复并等待 CI。
```bash
gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'
```


## 启动 Prompt

```
启动 "修复 CI 直到变绿" 循环。

目标：此分支的最新 CI 运行通过
最大迭代：8
迭代间命令：gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'
退出条件：最新运行结论为成功

步骤 1：找到最新失败的 CI 运行，读取日志，本地重现，修复根本原因，推送并验证。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/fix-ci-until-green](https://loops.elorm.xyz/loops/fix-ci-until-green)
