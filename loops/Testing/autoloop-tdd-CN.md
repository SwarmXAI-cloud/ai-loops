---
title: "自动循环 TDD"
slug: autoloop-tdd-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1576
installs: 1554
tags: [tdd, testing, red-green-refactor]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/autoloop-tdd](https://loops.elorm.xyz/loops/autoloop-tdd)

## 描述

测试优先循环：编写失败测试，实现最小通过代码，重构，重复。

## 目标

测试优先实现目标行为且套件为绿色

## 统计

- **触发方式：** 手动
- **最大迭代：** 12
- **检查命令：** `npm test`
- **退出条件：** 目标行为已覆盖且所有测试通过

## 步骤

### 1. 编写失败测试

编写下一个行为的针对性测试。
```bash
npm test -- --testPathPattern=<new-test>
```

### 2. 实现最小代码

编写使新测试通过的最小实现。

### 3. 验证绿色

运行新测试和完整套件确认。
```bash
npm test
```

### 4. 重构

清理重复和命名同时保持测试绿色。
```bash
npm test
```


## 启动 Prompt

```
启动 "自动循环 TDD" 循环。

目标：测试优先实现目标行为且套件为绿色
最大迭代：12
迭代间命令：npm test
退出条件：目标行为已覆盖且所有测试通过

步骤 1：为下一个行为编写失败测试，实现最小通过代码，重构，重复。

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

- **最佳适配：** Claude Code
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/autoloop-tdd](https://loops.elorm.xyz/loops/autoloop-tdd)
