---
title: "视觉回归直到匹配"
slug: visual-regression-until-match-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1301
installs: 1210
tags: [testing, visual, playwright, ui]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/visual-regression-until-match](https://loops.elorm.xyz/loops/visual-regression-until-match)

## 描述

在 UI 变更上运行 Playwright 或 Percy 视觉快照；修复意外 diff 直到基线有意匹配。

## 目标

视觉回归套件通过，仅有意 UI 变更

## 统计

- **触发方式：** 手动
- **最大迭代：** 6
- **检查命令：** `npx playwright test --grep @visual`
- **退出条件：** 视觉测试退出码为 0

## 步骤

### 1. 运行视觉测试

运行视觉回归测试。列出与基线不同的截图。
```bash
npx playwright test --grep @visual
```

### 2. 修复或批准

如果 diff 是 bug，修复 CSS/标记。如果是有意的，更新快照。


## 启动 Prompt

```
启动 "视觉回归直到匹配" 循环。

目标：视觉回归套件通过，仅有意 UI 变更
最大迭代：6
迭代间命令：npx playwright test --grep @visual
退出条件：视觉测试退出码为 0

步骤 1：运行视觉测试。修复意外 UI diff；仅对设计变更更新基线。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题
- 不要削弱、删除或跳过测试来让套件通过
- 不要用琐碎的始终通过的测试替换真实断言
- 优先修复生产代码而不是修补测试来变绿

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor

---

> 来源: [https://loops.elorm.xyz/loops/visual-regression-until-match](https://loops.elorm.xyz/loops/visual-regression-until-match)
