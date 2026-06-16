---
title: "Knip 直到干净"
slug: knip-until-clean-cn
category: Maintenance
trigger: 手动
author: loops!
official: ✅ 是
views: 1507
installs: 1463
tags: [maintenance, dead-code, deps]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/knip-until-clean](https://loops.elorm.xyz/loops/knip-until-clean)

## 描述

查找并移除死导出、未使用的文件和孤立依赖——循环直到 knip 报告干净。

## 目标

knip 报告没有未使用的代码或依赖

## 统计

- **触发方式：** 手动
- **最大迭代：** 5
- **检查命令：** `npx knip`
- **退出条件：** knip 退出码为 0

## 步骤

### 1. 运行 knip

运行 knip（或 depcheck）并分类未使用的文件、导出和依赖。
```bash
npx knip
```

### 2. 移除或说明

删除确认的死代码。对误报，添加 knip 忽略条目。


## 启动 Prompt

```
启动 "Knip 直到干净" 循环。

目标：knip 报告没有未使用的代码或依赖
最大迭代：5
迭代间命令：npx knip
退出条件：knip 退出码为 0

步骤 1：运行 knip。用最小 diff 移除死导出和未使用的依赖；验证测试仍通过。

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

> 来源: [https://loops.elorm.xyz/loops/knip-until-clean](https://loops.elorm.xyz/loops/knip-until-clean)
