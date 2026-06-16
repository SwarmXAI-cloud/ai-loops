---
title: "Pre-Commit Guard"
slug: pre-commit-guard
category: Testing
trigger: event
author: loops!
official: ✅ Yes
views: 1542
installs: 1910
tags: [hooks, testing, git, pre-commit]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/pre-commit-guard](https://loops.elorm.xyz/loops/pre-commit-guard)

## Description

Hook that runs tests before git commit commands to block commits when the suite is red.

## Goal

block git commits when tests are failing

## Stats

- **Trigger:** event
- **Max Iterations:** N/A
- **Check Command:** `npm test`
- **Exit Condition:** tests exit 0 before each commit

## Steps

### 1. Detect commit intent

When a git commit command is about to run, pause and run the test suite first.

### 2. Run tests

Run the full test suite before allowing the commit to proceed.
```bash
npm test
```

### 3. Block or allow

If tests fail, fix failures and re-run. Only allow the commit when tests pass.


## Kickoff Prompt

```
Install and run the "Pre-Commit Guard" loop.

Goal: block git commits when tests are failing.
Between iterations run: npm test
Exit when: tests exit 0 before each commit.

Step 1: Before any git commit, run tests. Fix failures before committing.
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

> Source: [https://loops.elorm.xyz/loops/pre-commit-guard](https://loops.elorm.xyz/loops/pre-commit-guard)
