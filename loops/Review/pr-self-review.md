---
title: "PR Self-Review"
slug: pr-self-review
category: Review
trigger: manual
author: loops!
official: ✅ Yes
views: 1982
installs: 1820
tags: [review, pr, quality]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/pr-self-review](https://loops.elorm.xyz/loops/pr-self-review)

## Description

Review your own diff like a senior reviewer, fix issues, and repeat for three passes before opening the PR.

## Goal

three clean self-review passes on the current diff

## Stats

- **Trigger:** manual
- **Max Iterations:** 3
- **Check Command:** `git diff main...HEAD`
- **Exit Condition:** three passes complete with no critical findings

## Steps

### 1. Review diff

Review the current branch diff. List bugs, edge cases, naming issues, and missing tests.

### 2. Address findings

Fix the highest-severity findings from the review with minimal scope.

### 3. Re-review

Review the updated diff and confirm prior findings are resolved.


## Kickoff Prompt

```
Start the "PR Self-Review" loop.

Goal: three clean self-review passes on the current diff
Max iterations: 3
Between iterations run: git diff main...HEAD
Exit when: three passes complete with no critical findings

Step 1: Review the diff like a senior reviewer. Fix findings, then re-review.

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

> Source: [https://loops.elorm.xyz/loops/pr-self-review](https://loops.elorm.xyz/loops/pr-self-review)
