---
title: "逐个依赖升级"
slug: dependency-upgrade-one-by-one-cn
category: Maintenance
trigger: 手动
author: loops!
official: ✅ 是
views: 1182
installs: 1592
tags: [dependencies, maintenance, upgrades]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one](https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one)

## 描述

每次迭代升级一个过时的包，修复损坏，提交——比批量 npm update 更安全。

## 目标

关键过时依赖已升级且测试通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 15
- **检查命令：** `npm outdated && npm test && npm run build`
- **退出条件：** npm outdated 显示没有关键包剩余或用户停止

## 步骤

### 1. 选择一个包

运行 npm outdated。选择影响最大的过时包。
```bash
npm outdated
```

### 2. 升级并修复

升级该单个包。修复类型错误、API 变更。
```bash
npm test && npm run build
```

### 3. 提交版本提升

提交信息如 chore(deps): bump <package> to <version>。


## 启动 Prompt

```
启动 "逐个依赖升级" 循环。

目标：关键过时依赖已升级且测试绿色
最大迭代：15
迭代间命令：npm outdated && npm test && npm run build
退出条件：npm outdated 显示无关键包剩余或用户停止

步骤 1：选择一个过时包，升级它，修复损坏，提交并停止。每次迭代一个包。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one](https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one)
