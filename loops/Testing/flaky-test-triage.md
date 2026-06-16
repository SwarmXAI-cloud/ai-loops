---
title: "Flaky Test Triage"
slug: flaky-test-triage
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1826
installs: 1053
tags: [testing, flaky, triage]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/flaky-test-triage](https://loops.elorm.xyz/loops/flaky-test-triage)

## Description

Run failing tests repeatedly, classify each failure as flaky or real, and fix only confirmed regressions.

## Goal

classify failing tests as flaky vs real and fix only real regressions

## Stats

- **Trigger:** manual
- **Max Iterations:** 5
- **Check Command:** `npm test -- --testPathPattern=<failing-suite>`
- **Exit Condition:** every failure is classified and real regressions are fixed or explicitly deferred

## Steps

### 1. Run failing tests

Run the failing test file or suite 3-5 times. Record pass/fail pattern per test.
```bash
npm test -- --testPathPattern=<failing-suite>
```

### 2. Classify failures

Label each failure as flaky (intermittent) or real (consistent).

### 3. Fix real failures

Fix confirmed real failures with minimal changes.

### 4. Confirm stability

Re-run the suite multiple times to confirm real failures are gone.
```bash
npm test -- --testPathPattern=<failing-suite>
```


## Kickoff Prompt

```
Start the "Flaky Test Triage" loop.

Goal: classify failing tests as flaky vs real and fix only real regressions
Max iterations: 5
Between iterations run: npm test -- --testPathPattern=<failing-suite>
Exit when: every failure is classified and real regressions are fixed or explicitly deferred

Step 1: Run the failing suite multiple times. Classify each failure, fix real ones, and document flaky behavior.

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

> Source: [https://loops.elorm.xyz/loops/flaky-test-triage](https://loops.elorm.xyz/loops/flaky-test-triage)
