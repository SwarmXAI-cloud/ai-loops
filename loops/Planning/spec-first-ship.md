---
title: "Spec-First Ship"
slug: spec-first-ship
category: Planning
trigger: manual
author: loops!
official: ✅ Yes
views: 2028
installs: 1234
tags: [planning, spec, requirements]
agents: [Claude Code, Cursor, Codex]
---

## Source
[https://loops.elorm.xyz/loops/spec-first-ship](https://loops.elorm.xyz/loops/spec-first-ship)

## Description

Implement from a written spec.md checklist — each iteration completes one unchecked requirement with verification.

## Goal

every requirement in spec.md is implemented and checked off

## Stats

- **Trigger:** manual
- **Max Iterations:** 15
- **Check Command:** `npm test`
- **Exit Condition:** spec.md has no unchecked requirements

## Steps

### 1. Read spec

Read spec.md. Pick the first unchecked requirement.

### 2. Implement requirement

Implement that single requirement with tests.

### 3. Verify

Run tests and manual checks listed in the spec.
```bash
npm test
```


## Kickoff Prompt

```
Start the "Spec-First Ship" loop.

Goal: every requirement in spec.md is implemented and checked off
Max iterations: 15
Between iterations run: npm test
Exit when: spec.md has no unchecked requirements

Step 1: Read spec.md, implement the first unchecked item, verify it, mark [x], and stop this iteration.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code, Cursor
- **All:** Claude Code, Cursor, Codex

---

> Source: [https://loops.elorm.xyz/loops/spec-first-ship](https://loops.elorm.xyz/loops/spec-first-ship)
