---
title: "格式化直到干净"
slug: format-until-clean-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1699
installs: 1706
tags: [format, prettier, quality]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/format-until-clean](https://loops.elorm.xyz/loops/format-until-clean)

## 描述

运行格式化程序，修复任何剩余的样式问题，循环直到代码库格式化后没有 diff。

## 目标

格式化程序运行干净，没有剩余 diff

## 统计

- **触发方式：** 手动
- **最大迭代：** 5
- **检查命令：** `npm run format`
- **退出条件：** 格式化命令成功且 git diff 为空

## 步骤

### 1. 运行格式化程序

运行项目格式化程序（prettier、biome 等）。
```bash
npm run format
```

### 2. 检查 diff

如果格式化更改了文件，审查 diff 是否有意外编辑。

### 3. 确认干净

重新运行格式化程序并确认工作树稳定。
```bash
npm run format && git diff --quiet
```


## 启动 Prompt

```
启动 "格式化直到干净" 循环。

目标：格式化程序运行干净，没有剩余 diff
最大迭代：5
迭代间命令：npm run format
退出条件：格式化命令成功且 git diff 为空

步骤 1：运行格式化程序。修复它无法自动修复的问题，然后重复。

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
- **全部：** Cursor

---

> 来源: [https://loops.elorm.xyz/loops/format-until-clean](https://loops.elorm.xyz/loops/format-until-clean)
