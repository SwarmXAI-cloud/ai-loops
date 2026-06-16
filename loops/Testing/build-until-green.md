---
title: "Build Until Green"
slug: build-until-green
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1892
installs: 1922
tags: [build, compile, ci]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/build-until-green](https://loops.elorm.xyz/loops/build-until-green)

## Description

Run the production build, fix compile and bundling errors, and loop until the build succeeds.

## Goal

production build succeeds

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `npm run build`
- **Exit Condition:** npm run build exits 0

## Steps

### 1. Run build

Run the project build command and capture all errors.
```bash
npm run build
```

### 2. Fix build errors

Fix compile, type, and bundling errors one at a time.

### 3. Re-run build

Run the build again and confirm errors are resolved.
```bash
npm run build
```


## Kickoff Prompt

```
Start the "Build Until Green" loop.

Goal: production build succeeds
Max iterations: 10
Between iterations run: npm run build
Exit when: npm run build exits 0

Step 1: Run the build. If it fails, fix the first error, then repeat until green.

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

> Source: [https://loops.elorm.xyz/loops/build-until-green](https://loops.elorm.xyz/loops/build-until-green)
