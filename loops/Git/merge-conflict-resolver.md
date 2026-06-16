---
title: "Merge Conflict Resolver"
slug: merge-conflict-resolver
category: Git
trigger: manual
author: loops!
official: ✅ Yes
views: 1552
installs: 1584
tags: [git, rebase, merge]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/merge-conflict-resolver](https://loops.elorm.xyz/loops/merge-conflict-resolver)

## Description

Rebase or merge target branch, resolve conflicts file by file, and loop until the branch is current and tests pass.

## Goal

branch is rebased on main with no conflicts and tests pass

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npm test`
- **Exit Condition:** rebase completes and tests exit 0

## Steps

### 1. Update branch

Fetch latest main and attempt rebase or merge.
```bash
git fetch origin && git rebase origin/main
```

### 2. Resolve conflicts

For each conflict, read both sides, preserve intent, and resolve.

### 3. Verify

Run tests after each resolution batch.
```bash
npm test
```


## Kickoff Prompt

```
Start the "Merge Conflict Resolver" loop.

Goal: branch is rebased on main with no conflicts and tests pass
Max iterations: 8
Between iterations run: npm test
Exit when: rebase completes and tests exit 0

Step 1: Rebase on main. Resolve conflicts one file at a time, run tests, continue.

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

> Source: [https://loops.elorm.xyz/loops/merge-conflict-resolver](https://loops.elorm.xyz/loops/merge-conflict-resolver)
