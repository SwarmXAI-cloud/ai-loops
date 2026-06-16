---
title: "npm 审计修复循环"
slug: npm-audit-fix-loop-cn
category: Security
trigger: 手动
author: loops!
official: ✅ 是
views: 1707
installs: 1810
tags: [security, npm, audit]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/npm-audit-fix-loop](https://loops.elorm.xyz/loops/npm-audit-fix-loop)

## 描述

逐个修复高/严重 npm 审计发现，附带测试验证——不是盲目地 npm audit fix --force。

## 目标

没有高或严重的 npm 审计漏洞

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `npm audit --audit-level=high && npm test`
- **退出条件：** npm audit 报告没有高/严重问题

## 步骤

### 1. 列出漏洞

运行 npm audit --json。选择最高严重级别的可修复问题（一次一个）。
```bash
npm audit --audit-level=high
```

### 2. 应用安全修复

对该公告使用 npm audit fix 或更新直接依赖版本。
```bash
npm test
```


## 启动 Prompt

```
启动 "npm 审计修复循环" 循环。

目标：没有高或严重的 npm 审计漏洞
最大迭代：10
迭代间命令：npm audit --audit-level=high && npm test
退出条件：npm audit 报告没有高/严重问题

步骤 1：选择一个高/严重公告，应用最安全的修复，运行测试，重复。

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

> 来源: [https://loops.elorm.xyz/loops/npm-audit-fix-loop](https://loops.elorm.xyz/loops/npm-audit-fix-loop)
