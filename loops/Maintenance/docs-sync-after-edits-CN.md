---
title: "编辑后文档同步"
slug: docs-sync-after-edits-cn
category: Maintenance
trigger: 手动
author: loops!
official: ✅ 是
views: 1406
installs: 1208
tags: [docs, maintenance, sync]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/docs-sync-after-edits](https://loops.elorm.xyz/loops/docs-sync-after-edits)

## 描述

代码变更后，找到受影响的文档并更新 README、API 参考和内联注释以保持一致。

## 目标

文档与当前代码变更保持一致

## 统计

- **触发方式：** 手动
- **最大迭代：** 3
- **检查命令：** `git diff main...HEAD --name-only`
- **退出条件：** 所有受影响的文档已更新并验证

## 步骤

### 1. 识别变更区域

审查当前 diff。列出变更的公共 API、配置选项和行为。

### 2. 查找过时文档

搜索 README、docs/ 和代码注释中引用已变更行为的内容。

### 3. 更新文档

更新文档以匹配代码。保持示例可运行和准确。

### 4. 验证准确性

对照 diff 重新阅读更新的文档。确认没有矛盾。


## 启动 Prompt

```
启动 "编辑后文档同步" 循环。

目标：文档与当前代码变更保持一致
最大迭代：3
迭代间命令：git diff main...HEAD --name-only
退出条件：所有受影响的文档已更新并验证

步骤 1：审查 diff，查找过时文档，更新它们，验证准确性。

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

> 来源: [https://loops.elorm.xyz/loops/docs-sync-after-edits](https://loops.elorm.xyz/loops/docs-sync-after-edits)
