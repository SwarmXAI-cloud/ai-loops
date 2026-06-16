---
title: "Guardrails Learning Loop"
slug: guardrails-learning-loop
category: Automation
trigger: manual
author: loops!
official: ✅ Yes
views: 2070
installs: 1713
tags: [ralph, guardrails, learning]
agents: [Cursor, Claude Code, Codex]
---

## Source
[https://loops.elorm.xyz/loops/guardrails-learning-loop](https://loops.elorm.xyz/loops/guardrails-learning-loop)

## Description

When a check fails twice the same way, append a guardrail sign to .ralph/guardrails.md so the next iteration avoids repeating it.

## Goal

tests and lint pass without repeating prior failure patterns

## Stats

- **Trigger:** manual
- **Max Iterations:** 12
- **Check Command:** `npm test && npm run lint`
- **Exit Condition:** all checks pass

## Steps

### 1. Read guardrails

Read .ralph/guardrails.md before any work. Treat each sign as a hard constraint.

### 2. Run checks

Run the project's backpressure commands.
```bash
npm test && npm run lint
```

### 3. Record failure sign

If the same error occurred before, append a concise sign to guardrails.md.

### 4. Fix with guardrails

Apply a fix that respects all guardrail signs.


## Kickoff Prompt

```
Start the "Guardrails Learning Loop" loop.

Goal: tests and lint pass without repeating prior failure patterns
Max iterations: 12
Between iterations run: npm test && npm run lint
Exit when: all checks pass

Step 1: Read .ralph/guardrails.md, run checks, and if a failure repeats, add a sign before fixing.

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

> Source: [https://loops.elorm.xyz/loops/guardrails-learning-loop](https://loops.elorm.xyz/loops/guardrails-learning-loop)
