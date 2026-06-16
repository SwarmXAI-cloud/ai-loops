---
title: "Changelog Sync After Ship"
slug: changelog-sync-after-ship
category: Docs
trigger: manual
author: loops!
official: ✅ Yes
views: 1369
installs: 1597
tags: [docs, changelog, release]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/changelog-sync-after-ship](https://loops.elorm.xyz/loops/changelog-sync-after-ship)

## Description

After shipping a feature, loop until CHANGELOG.md has a user-facing entry and conventional commits are reflected.

## Goal

CHANGELOG.md has accurate [Unreleased] entries for this ship

## Stats

- **Trigger:** manual
- **Max Iterations:** 3
- **Check Command:** `git log -5 --oneline`
- **Exit Condition:** changelog covers all user-visible changes

## Steps

### 1. Diff since last tag

List commits since the last release tag.
```bash
git log $(git describe --tags --abbrev=0 2>/dev/null || echo HEAD~20)..HEAD --oneline
```

### 2. Write changelog entry

Add a Keep-a-Changelog entry under [Unreleased].

### 3. Verify format

Confirm CHANGELOG follows project format.


## Kickoff Prompt

```
Start the "Changelog Sync After Ship" loop.

Goal: CHANGELOG.md has accurate [Unreleased] entries for this ship
Max iterations: 3
Between iterations run: git log -5 --oneline
Exit when: changelog covers all user-visible changes

Step 1: Review recent commits, write Keep-a-Changelog entries for user-visible changes, and verify completeness.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/changelog-sync-after-ship](https://loops.elorm.xyz/loops/changelog-sync-after-ship)
