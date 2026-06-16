---
title: "不稳定测试分类"
slug: flaky-test-triage-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1826
installs: 1053
tags: [testing, flaky, triage]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/flaky-test-triage](https://loops.elorm.xyz/loops/flaky-test-triage)

## 描述

反复运行失败的测试，将每个失败分类为不稳定或真实回归，仅修复确认的回归问题。

## 目标

将失败测试分类为不稳定或真实回归，仅修复真实回归

## 统计

- **触发方式：** 手动
- **最大迭代：** 5
- **检查命令：** `npm test -- --testPathPattern=<failing-suite>`
- **退出条件：** 每个失败都已分类，真实回归已修复或显式推迟

## 步骤

### 1. 运行失败测试

运行失败测试文件或套件 3-5 次。记录每个测试的通过/失败模式。
```bash
npm test -- --testPathPattern=<failing-suite>
```

### 2. 分类失败

将每个失败标记为不稳定（间歇性）或真实（一致性）。

### 3. 修复真实失败

用最小变更修复确认的真实失败。

### 4. 确认稳定

多次重新运行套件，确认真实失败已消失。
```bash
npm test -- --testPathPattern=<failing-suite>
```


## 启动 Prompt

```
启动 "不稳定测试分类" 循环。

目标：将失败测试分类为不稳定或真实回归，仅修复真实回归
最大迭代：5
迭代间命令：npm test -- --testPathPattern=<failing-suite>
退出条件：每个失败都已分类，真实回归已修复或显式推迟

步骤 1：多次运行失败套件。对每个失败分类，修复真实问题，记录不稳定行为。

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

- **最佳适配：** Claude Code, Cursor
- **全部：** Claude Code, Cursor

---

> 来源: [https://loops.elorm.xyz/loops/flaky-test-triage](https://loops.elorm.xyz/loops/flaky-test-triage)
