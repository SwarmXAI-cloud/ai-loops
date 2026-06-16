---
title: "Autoloop TDD"
slug: autoloop-tdd
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1576
installs: 1554
tags: [tdd, testing, red-green-refactor]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/autoloop-tdd](https://loops.elorm.xyz/loops/autoloop-tdd)

## Description

Test-first loop: write a failing test, implement the minimum code to pass, refactor, and repeat.

## Goal

implement the target behavior test-first with a green suite

## Stats

- **Trigger:** manual
- **Max Iterations:** 12
- **Check Command:** `npm test`
- **Exit Condition:** target behavior is covered and all tests pass

## Steps

### 1. Write failing test

Write a focused test for the next behavior.
```bash
npm test -- --testPathPattern=<new-test>
```

### 2. Implement minimum code

Write the smallest implementation that makes the new test pass.

### 3. Verify green

Run the new test and full suite to confirm.
```bash
npm test
```

### 4. Refactor

Clean up duplication and naming while keeping tests green.
```bash
npm test
```


## Kickoff Prompt

```
Start the "Autoloop TDD" loop.

Goal: implement the target behavior test-first with a green suite
Max iterations: 12
Between iterations run: npm test
Exit when: target behavior is covered and all tests pass

Step 1: Write a failing test for the next behavior, implement the minimum code to pass, refactor, and repeat.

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

- **Best For:** Claude Code
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/autoloop-tdd](https://loops.elorm.xyz/loops/autoloop-tdd)
