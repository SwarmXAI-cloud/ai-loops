---
title: "Coverage Until Threshold"
slug: coverage-until-threshold
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1797
installs: 1859
tags: [coverage, testing, quality]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/coverage-until-threshold](https://loops.elorm.xyz/loops/coverage-until-threshold)

## Description

Add focused tests until coverage meets your threshold (e.g. 80%), without changing production behavior unnecessarily.

## Goal

coverage meets the target threshold (default 80%) with all tests passing

## Stats

- **Trigger:** manual
- **Max Iterations:** 12
- **Check Command:** `npm test -- --coverage`
- **Exit Condition:** coverage threshold is met and tests exit 0

## Steps

### 1. Measure coverage

Run tests with coverage reporting enabled.
```bash
npm test -- --coverage
```

### 2. Add tests

Write the smallest tests needed to cover uncovered branches.

### 3. Re-measure

Re-run coverage and confirm threshold is met.
```bash
npm test -- --coverage
```


## Kickoff Prompt

```
Start the "Coverage Until Threshold" loop.

Goal: coverage meets the target threshold (default 80%) with all tests passing
Max iterations: 12
Between iterations run: npm test -- --coverage
Exit when: coverage threshold is met and tests exit 0

Step 1: Run coverage. Add focused tests for the biggest uncovered gaps, then repeat.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code, Cursor
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/coverage-until-threshold](https://loops.elorm.xyz/loops/coverage-until-threshold)
