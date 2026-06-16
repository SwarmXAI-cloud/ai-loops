---
title: "Docs Sync After Edits"
slug: docs-sync-after-edits
category: Maintenance
trigger: manual
author: loops!
official: ✅ Yes
views: 1406
installs: 1208
tags: [docs, maintenance, sync]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/docs-sync-after-edits](https://loops.elorm.xyz/loops/docs-sync-after-edits)

## Description

After code changes, find affected docs and update README, API references, and inline comments to match.

## Goal

documentation matches the current code changes

## Stats

- **Trigger:** manual
- **Max Iterations:** 3
- **Check Command:** `git diff main...HEAD --name-only`
- **Exit Condition:** all affected docs are updated and verified

## Steps

### 1. Identify changed areas

Review the current diff. List public APIs, config options, and behaviors that changed.

### 2. Find stale docs

Search README, docs/, and code comments for references to changed behavior.

### 3. Update documentation

Update docs to match the code. Keep examples runnable and accurate.

### 4. Verify accuracy

Re-read updated docs against the diff. Confirm no contradictions remain.


## Kickoff Prompt

```
Start the "Docs Sync After Edits" loop.

Goal: documentation matches the current code changes
Max iterations: 3
Between iterations run: git diff main...HEAD --name-only
Exit when: all affected docs are updated and verified

Step 1: Review the diff, find stale docs, update them, and verify accuracy.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor

---

> Source: [https://loops.elorm.xyz/loops/docs-sync-after-edits](https://loops.elorm.xyz/loops/docs-sync-after-edits)
