---
title: "合并后回归守卫"
slug: post-merge-regression-guard-cn
category: Testing
trigger: 事件触发
author: loops!
official: ✅ 是
views: 1560
installs: 1596
tags: [hooks, testing, git, merge]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/post-merge-regression-guard](https://loops.elorm.xyz/loops/post-merge-regression-guard)

## 描述

在 git merge 或 rebase 后运行冒烟测试的钩子，立即捕获集成回归问题。

## 目标

每次 merge 或 rebase 后冒烟测试立即通过

## 统计

- **触发方式：** 事件触发
- **最大迭代：** N/A
- **检查命令：** `npm run test:smoke`
- **退出条件：** 冒烟测试退出码为 0

## 步骤

### 1. 检测合并

确认刚刚完成了 merge 或 rebase。从 diff 统计中识别受影响区域。

### 2. 运行冒烟套件

运行快速冒烟测试套件。在开始新功能工作前修复任何失败。
```bash
npm run test:smoke
```


## 启动 Prompt

```
安装并运行 "合并后回归守卫" 循环。

目标：每次 merge 或 rebase 后冒烟测试立即通过
迭代间命令：npm run test:smoke
退出条件：冒烟测试退出码为 0

步骤 1：合并后，运行冒烟测试。在继续其他工作前修复回归。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题
- 不要削弱、删除或跳过测试来让套件通过
- 不要用琐碎的始终通过的测试替换真实断言
- 优先修复生产代码而不是修补测试来变绿

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/post-merge-regression-guard](https://loops.elorm.xyz/loops/post-merge-regression-guard)
