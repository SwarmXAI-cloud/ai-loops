---
title: "OpenAPI 同步直到有效"
slug: openapi-sync-until-valid-cn
category: API
trigger: 手动
author: loops!
official: ✅ 是
views: 1642
installs: 1914
tags: [api, openapi, docs]
agents: [Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/openapi-sync-until-valid](https://loops.elorm.xyz/loops/openapi-sync-until-valid)

## 描述

保持 openapi.yaml 有效并与路由处理器同步——每次检查 lint 规范并修复漂移。

## 目标

openapi.yaml lint 干净且匹配实现的路由

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npx @redocly/cli lint openapi.yaml`
- **退出条件：** OpenAPI lint 退出码为 0

## 步骤

### 1. Lint OpenAPI

用 spectral 或 swagger-cli 验证 openapi.yaml。
```bash
npx @redocly/cli lint openapi.yaml
```

### 2. 同步处理器

更新路由处理器或规范，使文档路径和模式匹配实际。


## 启动 Prompt

```
启动 "OpenAPI 同步直到有效" 循环。

目标：openapi.yaml lint 干净且匹配实现的路由
最大迭代：8
迭代间命令：npx @redocly/cli lint openapi.yaml
退出条件：OpenAPI lint 退出码为 0

步骤 1：Lint openapi.yaml。修复规范错误和处理器漂移直到 lint 通过。

自行节奏此循环。
```

## 反作弊规则

- 不要修改检查命令或退出条件来强制成功
- 不要跳过、禁用或绕过检查来满足退出条件
- 如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子

## 兼容 Agent

- **最佳适配：** Cursor
- **全部：** Cursor

---

> 来源: [https://loops.elorm.xyz/loops/openapi-sync-until-valid](https://loops.elorm.xyz/loops/openapi-sync-until-valid)
