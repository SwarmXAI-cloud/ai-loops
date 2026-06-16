---
title: "Independent Verifier Pass"
slug: independent-verifier-pass
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1188
installs: 1688
tags: [testing, review, verification]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/independent-verifier-pass](https://loops.elorm.xyz/loops/independent-verifier-pass)

## Description

When implementation claims done, a separate verifier pass runs build, lint, and tests with no access to the implementer's rationale.

## Goal

build, lint, and tests pass under independent verification

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npm run build && npm run lint && npm test`
- **Exit Condition:** all verifier commands exit 0

## Steps

### 1. Run verifier checks

As an independent verifier, run build, lint, and tests.
```bash
npm run build && npm run lint && npm test
```

### 2. Report gaps

List every failing check with file paths and error excerpts.

### 3. Fix or hand back

If failures exist, fix them or produce a concise failure report.


## Kickoff Prompt

```
Start the "Independent Verifier Pass" loop.

Goal: build, lint, and tests pass under independent verification
Max iterations: 8
Between iterations run: npm run build && npm run lint && npm test
Exit when: all verifier commands exit 0

Step 1: Run build, lint, and tests as a verifier. Trust only command output, not prior claims.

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

- **Best For:** Claude Code, Cursor
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/independent-verifier-pass](https://loops.elorm.xyz/loops/independent-verifier-pass)
