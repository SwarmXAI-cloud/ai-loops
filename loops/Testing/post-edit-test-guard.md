---
title: "Post-Edit Test Guard"
slug: post-edit-test-guard
category: Testing
trigger: event
author: loops!
official: ✅ Yes
views: 1305
installs: 1288
tags: [hooks, testing, regression]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/post-edit-test-guard](https://loops.elorm.xyz/loops/post-edit-test-guard)

## Description

Hook-based loop that runs related tests after file edits to catch regressions early.

## Goal

after each batch of file edits, related tests must pass before continuing

## Stats

- **Trigger:** event
- **Max Iterations:** N/A
- **Check Command:** `npm test -- --findRelatedTests <edited files>`
- **Exit Condition:** related tests exit 0

## Steps

### 1. Detect edited files

Identify which source files were edited in the last turn.

### 2. Run related tests

Run the smallest relevant test subset for edited files.
```bash
npm test -- --findRelatedTests
```


## Kickoff Prompt

```
Install and run the "Post-Edit Test Guard" loop.

Goal: after each batch of file edits, related tests must pass before continuing.
Between iterations run: npm test -- --findRelatedTests <edited files>
Exit when: related tests exit 0.

Step 1: After edits, run related tests. If they fail, fix before making more changes.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics
- Do not weaken, delete, or skip tests to make the suite pass
- Do not replace real assertions with trivial always-pass tests
- Prefer fixing production code over patching tests to go green

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/post-edit-test-guard](https://loops.elorm.xyz/loops/post-edit-test-guard)
