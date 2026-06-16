---
title: "测试直到变绿"
slug: test-until-green-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1689
installs: 1277
tags: [testing, tdd, ci]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/test-until-green](https://loops.elorm.xyz/loops/test-until-green)

## 描述

运行测试套件，在失败时修复最小的根本原因，重复直到每个测试通过。

## 目标

所有测试通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `npm test`
- **退出条件：** 测试退出码为 0

## 步骤

### 1. 运行测试

运行项目测试命令并捕获失败。
```bash
npm test
```

### 2. 修复失败

修复当前失败测试的最小的根本原因。

### 3. 重新运行测试

再次运行测试并验证向零失败的进展。
```bash
npm test
```


## 启动 Prompt

```
启动 "测试直到变绿" 循环。

目标：所有测试通过
最大迭代：10
迭代间命令：npm test
退出条件：测试退出码为 0

步骤 1：运行测试。如果有失败，修复最小的根本原因，然后重复。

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

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/test-until-green](https://loops.elorm.xyz/loops/test-until-green)
