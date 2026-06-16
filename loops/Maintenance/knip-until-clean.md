---
title: "Knip Until Clean"
slug: knip-until-clean
category: Maintenance
trigger: manual
author: loops!
official: ✅ Yes
views: 1507
installs: 1463
tags: [maintenance, dead-code, deps]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/knip-until-clean](https://loops.elorm.xyz/loops/knip-until-clean)

## Description

Find and remove dead exports, unused files, and orphan dependencies — loop until knip reports clean.

## Goal

knip reports no unused code or dependencies

## Stats

- **Trigger:** manual
- **Max Iterations:** 5
- **Check Command:** `npx knip`
- **Exit Condition:** knip exits 0

## Steps

### 1. Run knip

Run knip (or depcheck) and categorize unused files, exports, and dependencies.
```bash
npx knip
```

### 2. Remove or justify

Delete confirmed dead code. For false positives, add knip ignore entries.


## Kickoff Prompt

```
Start the "Knip Until Clean" loop.

Goal: knip reports no unused code or dependencies
Max iterations: 5
Between iterations run: npx knip
Exit when: knip exits 0

Step 1: Run knip. Remove dead exports and unused deps with minimal diffs; verify tests still pass.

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

> Source: [https://loops.elorm.xyz/loops/knip-until-clean](https://loops.elorm.xyz/loops/knip-until-clean)
