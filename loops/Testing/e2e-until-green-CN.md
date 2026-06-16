---
title: "E2E 直到变绿"
slug: e2e-until-green-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1536
installs: 1065
tags: [e2e, playwright, testing]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/e2e-until-green](https://loops.elorm.xyz/loops/e2e-until-green)

## 描述

运行端到端测试，修复 UI 和集成失败，循环直到 E2E 套件通过。

## 目标

E2E 套件通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `npm run test:e2e`
- **退出条件：** E2E 命令退出码为 0

## 步骤

### 1. 运行 E2E

运行项目的 E2E 测试命令并捕获失败。
```bash
npm run test:e2e
```

### 2. 修复失败

修复失败的 E2E 规范的最小的根本原因。

### 3. 重新运行 E2E

重新运行 E2E 直到所有规范通过。
```bash
npm run test:e2e
```


## 启动 Prompt

```
启动 "E2E 直到变绿" 循环。

目标：E2E 套件通过
最大迭代：10
迭代间命令：npm run test:e2e
退出条件：E2E 命令退出码为 0

步骤 1：运行 E2E 测试。修复第一个失败的规范，然后重复。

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
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/e2e-until-green](https://loops.elorm.xyz/loops/e2e-until-green)
