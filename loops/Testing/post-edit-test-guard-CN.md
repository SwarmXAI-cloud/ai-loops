---
title: "编辑后测试守卫"
slug: post-edit-test-guard-cn
category: Testing
trigger: 事件触发
author: loops!
official: ✅ 是
views: 1305
installs: 1288
tags: [hooks, testing, regression]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/post-edit-test-guard](https://loops.elorm.xyz/loops/post-edit-test-guard)

## 描述

基于钩子的循环，在文件编辑后运行相关测试以尽早捕获回归。

## 目标

每批文件编辑后，相关测试必须通过才能继续

## 统计

- **触发方式：** 事件触发
- **最大迭代：** N/A
- **检查命令：** `npm test -- --findRelatedTests <edited files>`
- **退出条件：** 相关测试退出码为 0

## 步骤

### 1. 检测编辑文件

识别上一轮中编辑了哪些源文件。

### 2. 运行相关测试

运行编辑文件的最小子集相关测试。
```bash
npm test -- --findRelatedTests
```


## 启动 Prompt

```
安装并运行 "编辑后测试守卫" 循环。

目标：每批文件编辑后，相关测试必须通过才能继续
迭代间命令：npm test -- --findRelatedTests <edited files>
退出条件：相关测试退出码为 0

步骤 1：编辑后，运行相关测试。如果失败，在继续修改前修复。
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

> 来源: [https://loops.elorm.xyz/loops/post-edit-test-guard](https://loops.elorm.xyz/loops/post-edit-test-guard)
