---
title: "PR 直到变绿再发布"
slug: ship-pr-until-green-cn
category: CI
trigger: 手动
author: loops!
official: ✅ 是
views: 1406
installs: 1805
tags: [pr, ci, ship, continuous-claude]
agents: [Claude Code, Cursor, Codex]
---

## 来源
[https://loops.elorm.xyz/loops/ship-pr-until-green](https://loops.elorm.xyz/loops/ship-pr-until-green)

## 描述

在分支上实现功能、运行本地测试、推送代码、打开 PR、等待 CI，循环直到所有检查通过且 PR 可合并。

## 目标

PR 已打开且所有 CI 检查通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `gh pr checks`
- **退出条件：** 所有 PR 检查均为成功

## 步骤

### 1. 实现与测试

进行针对性修改并运行本地测试。
```bash
npm test
```

### 2. 提交与推送

用清晰的信息提交并推送分支。

### 3. 打开或更新 PR

打开包含总结和测试计划的 PR，或更新已有 PR。
```bash
gh pr view --json statusCheckRollup,url
```

### 4. 修复 CI

如果 CI 失败，读取日志，本地修复一次，推送并重新等待。


## 启动 Prompt

```
启动 "PR 直到变绿再发布" 循环。

目标：PR 已打开且所有 CI 检查通过
最大迭代：10
迭代间命令：gh pr checks
退出条件：所有 PR 检查均为成功

步骤 1：实现变更、本地测试、推送、打开 PR，修复 CI 直到变绿。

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

> 来源: [https://loops.elorm.xyz/loops/ship-pr-until-green](https://loops.elorm.xyz/loops/ship-pr-until-green)
