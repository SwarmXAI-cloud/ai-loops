---
title: "每周安全审计"
slug: security-audit-weekly-cn
category: Maintenance
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1080
installs: 1818
tags: [security, npm, audit, maintenance]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/security-audit-weekly](https://loops.elorm.xyz/loops/security-audit-weekly)

## 描述

每周 npm 审计扫描，按严重程度分类漏洞，提议或应用安全补丁。

## 目标

交付每周 npm 审计摘要和修复计划

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** N/A
- **检查命令：** `npm audit --json`
- **退出条件：** 摘要已发布并附有优先修复

## 步骤

### 1. 运行 npm audit

运行 npm audit 并捕获发现。
```bash
npm audit --json
```

### 2. 分类发现

按严重程度和可利用性对漏洞分组。

### 3. 建议修复

推荐 npm audit fix、针对性覆盖或依赖版本提升。


## 启动 Prompt

```
/loop 7d 启动 "每周安全审计" 循环。

目标：交付每周 npm 审计摘要和修复计划
迭代间命令：npm audit --json
退出条件：摘要已发布并附有优先修复

步骤 1：运行 npm audit，按严重程度分类，建议安全的修复步骤。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/security-audit-weekly](https://loops.elorm.xyz/loops/security-audit-weekly)
