---
title: "Post-Merge Regression Guard"
slug: post-merge-regression-guard
category: Testing
trigger: event
author: loops!
official: ✅ Yes
views: 1560
installs: 1596
tags: [hooks, testing, git, merge]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/post-merge-regression-guard](https://loops.elorm.xyz/loops/post-merge-regression-guard)

## Description

Hook that runs smoke tests after git merge or rebase to catch integration regressions immediately.

## Goal

smoke tests pass immediately after every merge or rebase

## Stats

- **Trigger:** event
- **Max Iterations:** N/A
- **Check Command:** `npm run test:smoke`
- **Exit Condition:** smoke suite exits 0

## Steps

### 1. Detect merge

Confirm a merge or rebase just completed. Identify affected areas from the diff stat.

### 2. Run smoke suite

Run the fast smoke test suite. Fix any failures before starting new feature work.
```bash
npm run test:smoke
```


## Kickoff Prompt

```
Install and run the "Post-Merge Regression Guard" loop.

Goal: smoke tests pass immediately after every merge or rebase.
Between iterations run: npm run test:smoke
Exit when: smoke suite exits 0.

Step 1: After a merge, run smoke tests. Fix regressions before continuing other work.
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

> Source: [https://loops.elorm.xyz/loops/post-merge-regression-guard](https://loops.elorm.xyz/loops/post-merge-regression-guard)
