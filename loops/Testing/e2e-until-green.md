---
title: "E2E Until Green"
slug: e2e-until-green
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1536
installs: 1065
tags: [e2e, playwright, testing]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/e2e-until-green](https://loops.elorm.xyz/loops/e2e-until-green)

## Description

Run end-to-end tests, fix UI and integration failures, and loop until the E2E suite passes.

## Goal

E2E suite passes

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `npm run test:e2e`
- **Exit Condition:** E2E command exits 0

## Steps

### 1. Run E2E

Run the project's E2E test command and capture failures.
```bash
npm run test:e2e
```

### 2. Fix failures

Fix the smallest root cause for failing E2E specs.

### 3. Re-run E2E

Re-run E2E until all specs pass.
```bash
npm run test:e2e
```


## Kickoff Prompt

```
Start the "E2E Until Green" loop.

Goal: E2E suite passes
Max iterations: 10
Between iterations run: npm run test:e2e
Exit when: E2E command exits 0

Step 1: Run E2E tests. Fix the first failing spec, then repeat.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics
- Do not weaken, delete, or skip tests to make the suite pass
- Do not replace real assertions with trivial always-pass tests
- Prefer fixing production code over patching tests to go green

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/e2e-until-green](https://loops.elorm.xyz/loops/e2e-until-green)
