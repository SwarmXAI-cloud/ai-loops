---
title: "Fix CI Until Green"
slug: fix-ci-until-green
category: CI
trigger: manual
author: loops!
official: ✅ Yes
views: 2048
installs: 1423
tags: [ci, github, fix]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/fix-ci-until-green](https://loops.elorm.xyz/loops/fix-ci-until-green)

## Description

Fetch the latest failed CI run, reproduce the failure locally, fix it, and repeat until checks pass.

## Goal

latest CI run on this branch passes

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'`
- **Exit Condition:** latest run conclusion is success

## Steps

### 1. Fetch failed run

Find the latest failed CI run on this branch.
```bash
gh run list --branch $(git branch --show-current) --status failure --limit 1
```

### 2. Reproduce locally

Run the failing CI step locally.

### 3. Apply fix

Fix the root cause with a minimal diff.

### 4. Push and verify

Push the fix and wait for CI.
```bash
gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'
```


## Kickoff Prompt

```
Start the "Fix CI Until Green" loop.

Goal: latest CI run on this branch passes
Max iterations: 8
Between iterations run: gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'
Exit when: latest run conclusion is success

Step 1: Find the latest failed CI run, read logs, reproduce locally, fix root cause, push, and verify.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/fix-ci-until-green](https://loops.elorm.xyz/loops/fix-ci-until-green)
