---
title: "Ship PR Until Green"
slug: ship-pr-until-green
category: CI
trigger: manual
author: loops!
official: ✅ Yes
views: 1406
installs: 1805
tags: [pr, ci, ship, continuous-claude]
agents: [Claude Code, Cursor, Codex]
---

## Source
[https://loops.elorm.xyz/loops/ship-pr-until-green](https://loops.elorm.xyz/loops/ship-pr-until-green)

## Description

Implement on a branch, run tests, push, open a PR, wait for CI, and loop until checks pass and the PR is ready to merge.

## Goal

PR is open with all CI checks passing

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `gh pr checks`
- **Exit Condition:** all PR checks are success

## Steps

### 1. Implement and test

Make the scoped change and run local tests.
```bash
npm test
```

### 2. Commit and push

Commit with a clear message and push the branch.

### 3. Open or update PR

Open a PR with summary and test plan, or update existing PR.
```bash
gh pr view --json statusCheckRollup,url
```

### 4. Fix CI

If CI fails, read logs, fix once locally, push, and re-wait.


## Kickoff Prompt

```
Start the "Ship PR Until Green" loop.

Goal: PR is open with all CI checks passing
Max iterations: 10
Between iterations run: gh pr checks
Exit when: all PR checks are success

Step 1: Implement the change, test locally, push, open PR, and fix CI until green.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code, Cursor
- **All:** Claude Code, Cursor, Codex

---

> Source: [https://loops.elorm.xyz/loops/ship-pr-until-green](https://loops.elorm.xyz/loops/ship-pr-until-green)
