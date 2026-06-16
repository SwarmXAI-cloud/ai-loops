---
title: "合并冲突解决器"
slug: merge-conflict-resolver-cn
category: Git
trigger: 手动
author: loops!
official: ✅ 是
views: 1552
installs: 1584
tags: [git, rebase, merge]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/merge-conflict-resolver](https://loops.elorm.xyz/loops/merge-conflict-resolver)

## 描述

Rebase 或 merge 目标分支，逐个文件解决冲突，循环直到分支为最新且测试通过。

## 目标

分支已 rebase 到 main，无冲突且测试通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npm test`
- **退出条件：** rebase 完成且测试退出码为 0

## 步骤

### 1. 更新分支

获取最新的 main 并尝试 rebase 或 merge。
```bash
git fetch origin && git rebase origin/main
```

### 2. 解决冲突

对每个冲突，阅读双方代码，保留意图并解决。

### 3. 验证

每批解决后运行测试。
```bash
npm test
```


## 启动 Prompt

```
启动 "合并冲突解决器" 循环。

目标：分支已 rebase 到 main，无冲突且测试通过
最大迭代：8
迭代间命令：npm test
退出条件：rebase 完成且测试退出码为 0

步骤 1：Rebase 到 main。一次解决一个文件的冲突，运行测试，继续。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor, Claude Code
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/merge-conflict-resolver](https://loops.elorm.xyz/loops/merge-conflict-resolver)
