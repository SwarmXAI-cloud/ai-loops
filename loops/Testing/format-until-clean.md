---
title: "Format Until Clean"
slug: format-until-clean
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1699
installs: 1706
tags: [format, prettier, quality]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/format-until-clean](https://loops.elorm.xyz/loops/format-until-clean)

## Description

Run the formatter, fix any remaining style issues, and loop until the codebase formats cleanly with no diffs.

## Goal

formatter runs cleanly with no remaining diff

## Stats

- **Trigger:** manual
- **Max Iterations:** 5
- **Check Command:** `npm run format`
- **Exit Condition:** format command succeeds and git diff is empty

## Steps

### 1. Run formatter

Run the project formatter (prettier, biome, etc.).
```bash
npm run format
```

### 2. Check diff

If formatting changed files, review diff for unintended edits.

### 3. Confirm clean

Re-run formatter and confirm working tree is stable.
```bash
npm run format && git diff --quiet
```


## Kickoff Prompt

```
Start the "Format Until Clean" loop.

Goal: formatter runs cleanly with no remaining diff
Max iterations: 5
Between iterations run: npm run format
Exit when: format command succeeds and git diff is empty

Step 1: Run the formatter. Fix any issues it cannot auto-fix, then repeat.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics
- Do not weaken, delete, or skip tests to make the suite pass
- Do not replace real assertions with trivial always-pass tests
- Prefer fixing production code over patching tests to go green

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor

---

> Source: [https://loops.elorm.xyz/loops/format-until-clean](https://loops.elorm.xyz/loops/format-until-clean)
