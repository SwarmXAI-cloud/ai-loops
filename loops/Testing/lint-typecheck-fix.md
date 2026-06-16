---
title: "Lint and Typecheck Fix"
slug: lint-typecheck-fix
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1727
installs: 1897
tags: [lint, typescript, quality]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/lint-typecheck-fix](https://loops.elorm.xyz/loops/lint-typecheck-fix)

## Description

Run lint and typecheck, fix reported issues, and loop until the codebase is clean.

## Goal

lint and typecheck are clean

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npm run lint && npx tsc --noEmit`
- **Exit Condition:** both commands exit 0

## Steps

### 1. Run lint and typecheck

Run lint and TypeScript checks.
```bash
npm run lint && npx tsc --noEmit
```

### 2. Fix issues

Fix lint and type errors with minimal changes.


## Kickoff Prompt

```
Start the "Lint and Typecheck Fix" loop.

Goal: lint and typecheck are clean
Max iterations: 8
Between iterations run: npm run lint && npx tsc --noEmit
Exit when: both commands exit 0

Step 1: Run lint and typecheck. Fix reported issues with minimal diffs, then repeat.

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

> Source: [https://loops.elorm.xyz/loops/lint-typecheck-fix](https://loops.elorm.xyz/loops/lint-typecheck-fix)
