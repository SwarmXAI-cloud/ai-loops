---
title: "Staging Smoke Test"
slug: staging-smoke-test
category: DevOps
trigger: manual
author: loops!
official: ✅ Yes
views: 1405
installs: 1679
tags: [staging, smoke-test, deploy]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/staging-smoke-test](https://loops.elorm.xyz/loops/staging-smoke-test)

## Description

Run a fixed smoke checklist against staging after deploy: auth, core flows, and error budgets.

## Goal

staging smoke checklist passes

## Stats

- **Trigger:** manual
- **Max Iterations:** 6
- **Check Command:** `npm run smoke:staging`
- **Exit Condition:** smoke command exits 0

## Steps

### 1. Run smoke checklist

Execute the staging smoke script or manual checklist.
```bash
npm run smoke:staging
```

### 2. Fix failures

If smoke fails, trace logs, fix the smallest issue.

### 3. Confirm green

Re-run smoke until all checklist items pass.
```bash
npm run smoke:staging
```


## Kickoff Prompt

```
Start the "Staging Smoke Test" loop.

Goal: staging smoke checklist passes
Max iterations: 6
Between iterations run: npm run smoke:staging
Exit when: smoke command exits 0

Step 1: Run the staging smoke checklist. Fix the first failing item, then repeat.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/staging-smoke-test](https://loops.elorm.xyz/loops/staging-smoke-test)
