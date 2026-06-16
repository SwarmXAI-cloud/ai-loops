---
title: "无障碍审计直到干净"
slug: a11y-audit-until-clean-cn
category: Quality
trigger: 手动
author: loops!
official: ✅ 是
views: 1707
installs: 1500
tags: [a11y, quality, frontend]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/a11y-audit-until-clean](https://loops.elorm.xyz/loops/a11y-audit-until-clean)

## 描述

在变更的路由上运行自动化无障碍检查，修复违规，重复直到审计干净。

## 目标

变更的 UI 上没有严重的无障碍违规

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npm run test:a11y`
- **退出条件：** 无障碍审计退出码为 0

## 步骤

### 1. 运行无障碍审计

在变更页面上运行 axe、pa11y 或 eslint-plugin-jsx-a11y。
```bash
npm run test:a11y
```

### 2. 修复违规

修复标签、对比度、焦点顺序和 ARIA 角色。优先使用语义 HTML 而非 aria 技巧。


## 启动 Prompt

```
启动 "无障碍审计直到干净" 循环。

目标：变更的 UI 上没有严重的无障碍违规
最大迭代：8
迭代间命令：npm run test:a11y
退出条件：无障碍审计退出码为 0

步骤 1：在变更路由上运行无障碍审计。修复每个违规，优先处理键盘和屏幕阅读器问题。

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

> 来源: [https://loops.elorm.xyz/loops/a11y-audit-until-clean](https://loops.elorm.xyz/loops/a11y-audit-until-clean)
