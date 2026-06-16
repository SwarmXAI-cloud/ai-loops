---
title: "构建直到变绿"
slug: build-until-green-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1892
installs: 1922
tags: [build, compile, ci]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/build-until-green](https://loops.elorm.xyz/loops/build-until-green)

## 描述

运行生产构建，修复编译和打包错误，循环直到构建成功。

## 目标

生产构建成功

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `npm run build`
- **退出条件：** npm run build 退出码为 0

## 步骤

### 1. 运行构建

运行项目构建命令并捕获所有错误。
```bash
npm run build
```

### 2. 修复构建错误

一次修复一个编译、类型和打包错误。

### 3. 重新运行构建

再次运行构建并确认错误已解决。
```bash
npm run build
```


## 启动 Prompt

```
启动 "构建直到变绿" 循环。

目标：生产构建成功
最大迭代：10
迭代间命令：npm run build
退出条件：npm run build 退出码为 0

步骤 1：运行构建。如果失败，修复第一个错误，然后重复直到变绿。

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

> 来源: [https://loops.elorm.xyz/loops/build-until-green](https://loops.elorm.xyz/loops/build-until-green)
