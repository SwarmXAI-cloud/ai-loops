---
title: "部署验证循环"
slug: deploy-verification-loop-cn
category: DevOps
trigger: 间隔触发
author: loops!
official: ✅ 是
views: 1636
installs: 1888
tags: [deploy, devops, smoke-test]
agents: [Codex, Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/deploy-verification-loop](https://loops.elorm.xyz/loops/deploy-verification-loop)

## 描述

按间隔在部署后访问健康检查和冒烟端点，直到所有检查返回健康响应。

## 目标

所有部署后健康检查和冒烟端点返回成功

## 统计

- **触发方式：** 间隔触发
- **最大迭代：** 8
- **检查命令：** `curl -fsS <your-health-url>`
- **退出条件：** 每个配置的端点都成功

## 步骤

### 1. 检查健康端点

curl 配置的健康/冒烟 URL。
```bash
curl -fsS https://your-app.example/health
```

### 2. 调查失败

如果任何端点失败，检查最近的部署日志。

### 3. 重新验证

修复后重新运行健康检查。


## 启动 Prompt

```
/loop 15m 启动 "部署验证循环" 循环。

目标：所有部署后健康检查和冒烟端点返回成功
最大迭代：8
迭代间命令：curl -fsS <your-health-url>
退出条件：每个配置的端点都成功

步骤 1：访问健康/冒烟 URL。如果有失败，检查部署日志并修复或上报。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Codex, Cursor
- **全部：** Codex, Cursor, Claude Code

---

> 来源: [https://loops.elorm.xyz/loops/deploy-verification-loop](https://loops.elorm.xyz/loops/deploy-verification-loop)
