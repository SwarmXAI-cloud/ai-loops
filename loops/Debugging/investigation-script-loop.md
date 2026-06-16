---
title: "Investigation Script Loop"
slug: investigation-script-loop
category: Debugging
trigger: manual
author: loops!
official: ✅ Yes
views: 1518
installs: 1029
tags: [debugging, repro, scripts]
agents: [Cursor, Claude Code, Codex]
---

## Source
[https://loops.elorm.xyz/loops/investigation-script-loop](https://loops.elorm.xyz/loops/investigation-script-loop)

## Description

Write a small throwaway script to reproduce a bug, run it, read output, and iterate until the root cause is proven.

## Goal

prove the root cause with a minimal repro script

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `node scripts/investigate.mjs`
- **Exit Condition:** script output demonstrates root cause

## Steps

### 1. Write probe script

Create a ~20-line script that reproduces the bug.

### 2. Run and read

Execute the script and capture stdout/stderr.

### 3. Adjust hypothesis

Update the script or notes based on output.


## Kickoff Prompt

```
Start the "Investigation Script Loop" loop.

Goal: prove the root cause with a minimal repro script
Max iterations: 8
Between iterations run: node scripts/investigate.mjs
Exit when: script output demonstrates root cause

Step 1: Write a tiny throwaway script that reproduces the issue. Run it and iterate on what the output shows.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code, Codex

---

> Source: [https://loops.elorm.xyz/loops/investigation-script-loop](https://loops.elorm.xyz/loops/investigation-script-loop)
