---
title: "每周依赖审计"
slug: dependency-audit-weekly-cn
category: Maintenance
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1707
installs: 1208
tags: [dependencies, maintenance, security]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/dependency-audit-weekly](https://loops.elorm.xyz/loops/dependency-audit-weekly)

## 描述

每周循环检查过时依赖、建议安全升级并打开摘要。

## 目标

交付每周依赖审计摘要

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** N/A
- **检查命令：** `npm outdated || true`
- **退出条件：** 摘要已发布并附有推荐升级

## 步骤

### 1. 列出过时包

运行 npm outdated 并总结主要与补丁更新。
```bash
npm outdated || true
```

### 2. 建议升级

推荐安全升级。标记破坏性变更。


## 启动 Prompt

```
/loop 7d 启动 "每周依赖审计" 循环。

目标：交付每周依赖审计摘要
迭代间命令：npm outdated || true
退出条件：摘要已发布并附有推荐升级

步骤 1：运行 npm outdated，分类更新，建议安全升级计划。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/dependency-audit-weekly](https://loops.elorm.xyz/loops/dependency-audit-weekly)
