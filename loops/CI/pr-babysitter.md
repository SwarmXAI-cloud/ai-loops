---
title: "PR Babysitter"
slug: pr-babysitter
category: CI
trigger: interval
author: loops!
official: ✅ Yes
views: 1185
installs: 1778
tags: [pr, github, ci, boris-cherny]
agents: [Codex, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/pr-babysitter](https://loops.elorm.xyz/loops/pr-babysitter)

## Description

Every 15 minutes, inspect open PRs with a watch label: nudge reviewers, fix CI, rebase if behind main.

## Goal

open PRs labeled codex-watch are healthy (CI green, rebased, not stale)

## Stats

- **Trigger:** interval
- **Max Iterations:** 20
- **Check Command:** `gh pr list --label "codex-watch"`
- **Exit Condition:** each watched PR is green and current, or escalated

## Steps

### 1. List watched PRs

List open PRs with the watch label.
```bash
gh pr list --label "codex-watch" --json number,title,mergeable,statusCheckRollup
```

### 2. Triage each PR

For each PR: if CI failed, fix once; if behind main, rebase.

### 3. Escalate blockers

Stop on merge conflicts needing product decisions.


## Kickoff Prompt

```
/loop 15m Start the "PR Babysitter" loop.

Goal: open PRs labeled codex-watch are healthy (CI green, rebased, not stale).
Max iterations: 20.
Between iterations run: gh pr list --label "codex-watch"
Exit when: each watched PR is green and current, or escalated.

Step 1: List watched PRs. Fix CI once, rebase if behind, comment if stale. Escalate repeated failures.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Codex, Cursor
- **All:** Codex, Cursor

---

> Source: [https://loops.elorm.xyz/loops/pr-babysitter](https://loops.elorm.xyz/loops/pr-babysitter)
