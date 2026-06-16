---
title: "npm Audit Fix Loop"
slug: npm-audit-fix-loop
category: Security
trigger: manual
author: loops!
official: ✅ Yes
views: 1707
installs: 1810
tags: [security, npm, audit]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/npm-audit-fix-loop](https://loops.elorm.xyz/loops/npm-audit-fix-loop)

## Description

Fix high/critical npm audit findings one at a time with test verification — not a blind npm audit fix --force.

## Goal

no high or critical npm audit vulnerabilities

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `npm audit --audit-level=high && npm test`
- **Exit Condition:** npm audit reports no high/critical issues

## Steps

### 1. List vulnerabilities

Run npm audit --json. Pick the highest severity fixable issue (one at a time).
```bash
npm audit --audit-level=high
```

### 2. Apply safe fix

Use npm audit fix for that advisory or bump the direct dependency.
```bash
npm test
```


## Kickoff Prompt

```
Start the "npm Audit Fix Loop" loop.

Goal: no high or critical npm audit vulnerabilities
Max iterations: 10
Between iterations run: npm audit --audit-level=high && npm test
Exit when: npm audit reports no high/critical issues

Step 1: Pick one high/critical advisory, apply the safest fix, run tests, and repeat.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/npm-audit-fix-loop](https://loops.elorm.xyz/loops/npm-audit-fix-loop)
