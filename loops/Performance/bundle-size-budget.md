---
title: "Bundle Size Budget"
slug: bundle-size-budget
category: Performance
trigger: manual
author: loops!
official: ✅ Yes
views: 1708
installs: 1413
tags: [performance, bundle, frontend]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/bundle-size-budget](https://loops.elorm.xyz/loops/bundle-size-budget)

## Description

Ship features without bloating the client bundle — loop until size checks pass under your budget threshold.

## Goal

client bundle stays under the size-limit budget

## Stats

- **Trigger:** manual
- **Max Iterations:** 6
- **Check Command:** `npm run build && npm run size-limit`
- **Exit Condition:** size-limit exits 0

## Steps

### 1. Measure bundle

Run the production build and bundle size check.
```bash
npm run build && npm run size-limit
```

### 2. Trim or lazy-load

If over budget: dynamic-import heavy modules, remove unused deps, or split routes.


## Kickoff Prompt

```
Start the "Bundle Size Budget" loop.

Goal: client bundle stays under the size-limit budget
Max iterations: 6
Between iterations run: npm run build && npm run size-limit
Exit when: size-limit exits 0

Step 1: Build and measure bundle size. If over budget, lazy-load or trim deps until size-limit passes.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor

---

> Source: [https://loops.elorm.xyz/loops/bundle-size-budget](https://loops.elorm.xyz/loops/bundle-size-budget)
