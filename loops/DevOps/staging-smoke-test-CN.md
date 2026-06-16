---
title: "预发布冒烟测试"
slug: staging-smoke-test-cn
category: DevOps
trigger: 手动
author: loops!
official: ✅ 是
views: 1405
installs: 1679
tags: [staging, smoke-test, deploy]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/staging-smoke-test](https://loops.elorm.xyz/loops/staging-smoke-test)

## 描述

部署后对预发布环境运行固定冒烟检查清单：认证、核心流程和错误预算。

## 目标

预发布冒烟检查清单通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 6
- **检查命令：** `npm run smoke:staging`
- **退出条件：** 冒烟命令退出码为 0

## 步骤

### 1. 运行冒烟检查清单

执行预发布冒烟脚本或手动检查清单。
```bash
npm run smoke:staging
```

### 2. 修复失败

如果冒烟失败，跟踪日志，修复最小问题。

### 3. 确认为绿色

重新运行冒烟直到所有检查项通过。
```bash
npm run smoke:staging
```


## 启动 Prompt

```
启动 "预发布冒烟测试" 循环。

目标：预发布冒烟检查清单通过
最大迭代：6
迭代间命令：npm run smoke:staging
退出条件：冒烟命令退出码为 0

步骤 1：运行预发布冒烟检查清单。修复第一个失败项，然后重复。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/staging-smoke-test](https://loops.elorm.xyz/loops/staging-smoke-test)
