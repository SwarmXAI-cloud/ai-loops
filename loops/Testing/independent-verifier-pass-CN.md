---
title: "独立验证器检查"
slug: independent-verifier-pass-cn
category: Testing
trigger: 手动
author: loops!
official: ✅ 是
views: 1188
installs: 1688
tags: [testing, review, verification]
agents: [Claude Code, Cursor]
---

## 来源
[https://loops.elorm.xyz/loops/independent-verifier-pass](https://loops.elorm.xyz/loops/independent-verifier-pass)

## 描述

当实现声称完成时，一个独立的验证器检查运行构建、lint 和测试，不访问实现者的理由。

## 目标

构建、lint 和测试在独立验证下通过

## 统计

- **触发方式：** 手动
- **最大迭代：** 8
- **检查命令：** `npm run build && npm run lint && npm test`
- **退出条件：** 所有验证器命令退出码为 0

## 步骤

### 1. 运行验证器检查

作为独立验证器，运行构建、lint 和测试。
```bash
npm run build && npm run lint && npm test
```

### 2. 报告差距

列出每个失败的检查，附上文件路径和错误摘要。

### 3. 修复或交回

如果存在失败，修复它们或生成简洁的失败报告。


## 启动 Prompt

```
启动 "独立验证器检查" 循环。

目标：构建、lint 和测试在独立验证下通过
最大迭代：8
迭代间命令：npm run build && npm run lint && npm test
退出条件：所有验证器命令退出码为 0

步骤 1：以验证器身份运行构建、lint 和测试。只信任命令输出，而非之前的声明。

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

> 来源: [https://loops.elorm.xyz/loops/independent-verifier-pass](https://loops.elorm.xyz/loops/independent-verifier-pass)
