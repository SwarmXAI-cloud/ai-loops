---
title: "去 AI 污染检查"
slug: de-sloppify-pass-cn
category: Review
trigger: 手动
author: loops!
official: ✅ 是
views: 1981
installs: 1825
tags: [review, quality, cleanup]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/de-sloppify-pass](https://loops.elorm.xyz/loops/de-sloppify-pass)

## 描述

实现后，运行清理检查：移除调试代码、收紧命名、删除死分支、与项目规范对齐。

## 目标

最近的变更是干净、最小且符合规范的

## 统计

- **触发方式：** 手动
- **最大迭代：** 4
- **检查命令：** `npm run lint && npm test`
- **退出条件：** 审查发现 no slop 且检查通过

## 步骤

### 1. 扫描 AI 污染

审查最近的变更是否存在调试日志、注释代码、TODO hack。

### 2. 清理

应用最小修复：删除死代码、提取辅助函数。

### 3. 验证

运行 lint 和测试确保清理未破坏行为。
```bash
npm run lint && npm test
```


## 启动 Prompt

```
启动 "去 AI 污染检查" 循环。

目标：最近的变更是干净、最小且符合规范的
最大迭代：4
迭代间命令：npm run lint && npm test
退出条件：审查未发现 AI 污染且检查通过

步骤 1：审查 diff 中的调试代码、死分支和命名问题。用最小 diff 修复它们。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/de-sloppify-pass](https://loops.elorm.xyz/loops/de-sloppify-pass)
