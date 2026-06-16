---
title: "API 契约直到匹配"
slug: api-contract-until-match-cn
category: API
trigger: 手动
author: loops!
official: ✅ 是
views: 1732
installs: 1551
tags: [api, openapi, contract-testing]
agents: [Cursor, Claude Code]
---

## 来源
[https://loops.elorm.xyz/loops/api-contract-until-match](https://loops.elorm.xyz/loops/api-contract-until-match)

## 描述

循环直到 API 响应匹配 OpenAPI 或 JSON Schema 契约——捕获文档和实现之间的漂移。

## 目标

API 实现匹配已发布的契约

## 统计

- **触发方式：** 手动
- **最大迭代：** 10
- **检查命令：** `npm run test:contract`
- **退出条件：** 契约测试套件退出码为 0

## 步骤

### 1. 运行契约测试

针对 openapi.yaml 或 schema 夹具运行契约测试。
```bash
npm run test:contract
```

### 2. 修复实现或规范

做最小的变更：更新处理器类型或修正规范。


## 启动 Prompt

```
启动 "API 契约直到匹配" 循环。

目标：API 实现匹配已发布的契约
最大迭代：10
迭代间命令：npm run test:contract
退出条件：契约测试套件退出码为 0

步骤 1：运行契约测试。用最小 diff 修复每个模式/响应不匹配，然后重新运行。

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

> 来源: [https://loops.elorm.xyz/loops/api-contract-until-match](https://loops.elorm.xyz/loops/api-contract-until-match)
