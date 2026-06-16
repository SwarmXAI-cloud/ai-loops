---
title: "PR Watch Loop"
slug: pr-watch-loop
category: CI
trigger: interval
author: loops!
official: ✅ Yes
views: 1639
installs: 1444
tags: [ci, pr, watch, codex]
agents: [Codex, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/pr-watch-loop](https://loops.elorm.xyz/loops/pr-watch-loop)

## Description

Poll open PRs labeled codex-watch every 15 minutes, review activity, and flag regressions or stale threads.

## Goal

keep codex-watch PRs healthy and unblocked

## Stats

- **Trigger:** interval
- **Max Iterations:** N/A
- **Check Command:** `gh pr list --label codex-watch --json number,title,state,statusCheckRollup`
- **Exit Condition:** status report is delivered for every watched PR

## Steps

### 1. List watched PRs

List open PRs with the codex-watch label.
```bash
gh pr list --label codex-watch --json number,title,state,statusCheckRollup
```

### 2. Check CI and reviews

For each watched PR, check failing checks, unresolved review comments.

### 3. Report or act

Post a brief status update. Fix trivial CI failures or ping the author.


## Kickoff Prompt

```
/loop 15m Start the "PR Watch Loop".

Goal: keep codex-watch PRs healthy and unblocked.
Between iterations run: gh pr list --label codex-watch --json number,title,state,statusCheckRollup
Exit when: status report is delivered for every watched PR.

Step 1: List codex-watch PRs, check CI and reviews, and report or fix trivial blockers.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Codex, Cursor
- **All:** Codex, Cursor

---

> Source: [https://loops.elorm.xyz/loops/pr-watch-loop](https://loops.elorm.xyz/loops/pr-watch-loop)
