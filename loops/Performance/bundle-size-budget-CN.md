---
title: "包大小预算"
slug: bundle-size-budget-cn
category: Performance
trigger: 手动
author: loops!
official: ✅ 是
views: 1708
installs: 1413
tags: [performance, bundle, frontend]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/bundle-size-budget](https://loops.elorm.xyz/loops/bundle-size-budget)

## 描述

发布功能时不会膨胀客户端包——循环直到大小检查在预算阈值内通过。

## 目标

客户端包保持在大小限制预算内

## 统计

- **触发方式：** 手动
- **最大迭代：** 6
- **检查命令：** `npm run build && npm run size-limit`
- **退出条件：** size-limit 退出码为 0

## 步骤

### 1. 测量包

运行生产构建和包大小检查。
```bash
npm run build && npm run size-limit
```

### 2. 修剪或懒加载

如果超预算：动态导入重模块，移除未使用的依赖，或拆分路由。


## 启动 Prompt

```
启动 "包大小预算" 循环。

目标：客户端包保持在大小限制预算内
最大迭代：6
迭代间命令：npm run build && npm run size-limit
退出条件：size-limit 退出码为 0

步骤 1：构建并测量包大小。如果超预算，懒加载或修剪依赖直到通过。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor

---

> 来源: [https://loops.elorm.xyz/loops/bundle-size-budget](https://loops.elorm.xyz/loops/bundle-size-budget)
