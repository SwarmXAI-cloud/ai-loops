---
title: "De-Sloppify Pass"
slug: de-sloppify-pass
category: Review
trigger: manual
author: loops!
official: ✅ Yes
views: 1981
installs: 1825
tags: [review, quality, cleanup]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/de-sloppify-pass](https://loops.elorm.xyz/loops/de-sloppify-pass)

## Description

After implementation, run a cleanup pass: remove debug code, tighten naming, delete dead branches, and align with project conventions.

## Goal

recent changes are clean, minimal, and convention-aligned

## Stats

- **Trigger:** manual
- **Max Iterations:** 4
- **Check Command:** `npm run lint && npm test`
- **Exit Condition:** review finds no slop and checks pass

## Steps

### 1. Scan for slop

Review recent changes for debug logs, commented code, TODO hacks.

### 2. Clean up

Apply minimal fixes: delete dead code, extract helpers.

### 3. Verify

Run lint and tests to ensure cleanup did not break behavior.
```bash
npm run lint && npm test
```


## Kickoff Prompt

```
Start the "De-Sloppify Pass" loop.

Goal: recent changes are clean, minimal, and convention-aligned
Max iterations: 4
Between iterations run: npm run lint && npm test
Exit when: review finds no slop and checks pass

Step 1: Review the diff for debug code, dead branches, and naming issues. Fix them with minimal diffs.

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

> Source: [https://loops.elorm.xyz/loops/de-sloppify-pass](https://loops.elorm.xyz/loops/de-sloppify-pass)
