---
title: "迁移直到应用"
slug: migration-until-applied-cn
category: Database
trigger: 手动
author: loops!
official: ✅ 是
views: 1642
installs: 1647
tags: [database, prisma, migrations]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/migration-until-applied](https://loops.elorm.xyz/loops/migration-until-applied)

## 描述

运行数据库迁移，修复模式问题，循环直到迁移在开发环境中干净地应用。

## 目标

所有数据库迁移干净地应用

## 统计

- **触发方式：** 手动
- **最大迭代：** 6
- **检查命令：** `npx prisma migrate status`
- **退出条件：** 迁移状态显示没有待处理的失败

## 步骤

### 1. 运行迁移

使用项目的迁移命令应用待处理的迁移。
```bash
npx prisma migrate dev
```

### 2. 修复模式错误

如果迁移失败，修复模式或 SQL。

### 3. 验证

确认迁移历史一致。
```bash
npx prisma migrate status
```


## 启动 Prompt

```
启动 "迁移直到应用" 循环。

目标：所有数据库迁移干净地应用
最大迭代：6
迭代间命令：npx prisma migrate status
退出条件：迁移状态显示没有待处理的失败

步骤 1：运行迁移。修复模式或 SQL 错误，然后重复直到状态干净。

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

> 来源: [https://loops.elorm.xyz/loops/migration-until-applied](https://loops.elorm.xyz/loops/migration-until-applied)
