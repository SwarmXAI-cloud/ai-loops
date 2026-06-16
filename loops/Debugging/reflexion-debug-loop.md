---
title: "Reflexion Debug Loop"
slug: reflexion-debug-loop
category: Debugging
trigger: manual
author: loops!
official: ✅ Yes
views: 1340
installs: 1198
tags: [debugging, reflexion, memory]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/reflexion-debug-loop](https://loops.elorm.xyz/loops/reflexion-debug-loop)

## Description

On each failed repro attempt, write a short reflection to disk, then retry with that memory — avoids repeating the same wrong fix.

## Goal

the failing test or repro passes

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npm test -- --testNamePattern=<failing-test>`
- **Exit Condition:** the repro test exits 0

## Steps

### 1. Reproduce bug

Run the minimal repro steps or failing test.
```bash
npm test -- --testNamePattern=<failing-test>
```

### 2. Reflect on failure

Append to .loops/reflexion.md: what you tried, what failed.

### 3. Apply targeted fix

Read reflexion.md. Apply a different fix than prior attempts.


## Kickoff Prompt

```
Start the "Reflexion Debug Loop" loop.

Goal: the failing test or repro passes
Max iterations: 8
Between iterations run: npm test -- --testNamePattern=<failing-test>
Exit when: the repro test exits 0

Step 1: Reproduce the bug. If it fails, append a reflection to .loops/reflexion.md before trying a new fix.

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

> Source: [https://loops.elorm.xyz/loops/reflexion-debug-loop](https://loops.elorm.xyz/loops/reflexion-debug-loop)
