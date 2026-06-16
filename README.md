# Agent Loops 集合

从 [loops!](https://loops.elorm.xyz/loops) 抓取并整理的 **40 个 AI Agent 循环工作流**，覆盖 **15 个分类**。每个 loop 提供英文原版和中文翻译版。

## 目录结构

```
loops/
├── README.md                 # 索引文件
├── API/                      # 2 loops
├── Automation/               # 2 loops
├── CI/                       # 5 loops
├── Database/                 # 1 loop
├── Debugging/                # 2 loops
├── DevOps/                   # 2 loops
├── Docs/                     # 1 loop
├── Git/                      # 1 loop
├── Maintenance/              # 5 loops
├── Performance/              # 1 loop
├── Planning/                 # 1 loop
├── Quality/                  # 1 loop
├── Review/                   # 2 loops
├── Security/                 # 1 loop
└── Testing/                  # 13 loops
```

## 文件命名

- **`{slug}.md`** — 英文原版
- **`{slug}-CN.md`** — 中文翻译版

每个文件包含：

| 字段 | 说明 |
|------|------|
| Source | 来源链接 |
| Description | 描述 |
| Goal | 目标 |
| Stats | 触发方式、最大迭代、检查命令、退出条件 |
| Steps | 步骤（含检查命令） |
| Kickoff Prompt | 可直接复制给 AI Agent 的启动 Prompt |
| Anti-Gaming Rules | 反作弊规则 |
| Compatible Agents | 兼容 Agent 列表 |

## 快速使用

直接复制 loop 文件中的 **Kickoff Prompt** 到你的 Cursor、Claude Code、Codex 等 AI 编码助手中即可使用。

## 数据来源

[loops!](https://loops.elorm.xyz/loops) — Built by [elorm](https://elorm.xyz)

## 许可证

[MIT](./LICENSE)

Copyright (c) 2026 swarmxai-cloud
