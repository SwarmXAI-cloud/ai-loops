---
title: "Test Until Green"
slug: test-until-green
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1689
installs: 1277
tags: [testing, tdd, ci]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/test-until-green](https://loops.elorm.xyz/loops/test-until-green)

## Description

Run your test suite, fix the smallest root cause on failure, and repeat until every test passes.

## Goal

all tests pass

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `npm test`
- **Exit Condition:** tests exit 0

## Steps

### 1. Run tests

Run the project test command and capture failures.
```bash
npm test
```

### 2. Fix failures

Fix the smallest root cause for the current failing tests.

### 3. Re-run tests

Run tests again and verify progress toward zero failures.
```bash
npm test
```


## Kickoff Prompt

```
Start the "Test Until Green" loop.

Goal: all tests pass
Max iterations: 10
Between iterations run: npm test
Exit when: tests exit 0

Step 1: Run tests. If there are failures, fix the smallest root cause, then repeat.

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

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/test-until-green](https://loops.elorm.xyz/loops/test-until-green)
