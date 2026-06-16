---
title: "CI Failure Watcher"
slug: ci-failure-watcher
category: CI
trigger: interval
author: loops!
official: ✅ Yes
views: 1806
installs: 1107
tags: [ci, github, devops]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/ci-failure-watcher](https://loops.elorm.xyz/loops/ci-failure-watcher)

## Description

Poll CI on an interval, investigate failures when checks go red, and push fixes until green.

## Goal

latest CI run on this branch is green

## Stats

- **Trigger:** interval
- **Max Iterations:** 12
- **Check Command:** `gh run list --branch $(git branch --show-current) --limit 1`
- **Exit Condition:** latest run conclusion is success

## Steps

### 1. Check CI status

Check the latest CI run for the current branch using gh CLI.
```bash
gh run list --branch $(git branch --show-current) --limit 1
```

### 2. Investigate failure

If CI failed, read logs, identify the root cause, and apply the smallest fix.

### 3. Verify locally

Run the failing CI step locally before pushing again.


## Kickoff Prompt

```
/loop 5m Start the "CI Failure Watcher" loop.

Goal: latest CI run on this branch is green.
Max iterations: 12.
Between iterations run: gh run list --branch $(git branch --show-current) --limit 1
Exit when: latest run conclusion is success.

Step 1: Check CI status. If failed, read logs, fix root cause, verify locally, and push if needed.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/ci-failure-watcher](https://loops.elorm.xyz/loops/ci-failure-watcher)
