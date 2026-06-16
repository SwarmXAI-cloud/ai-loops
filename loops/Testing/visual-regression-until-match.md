---
title: "Visual Regression Until Match"
slug: visual-regression-until-match
category: Testing
trigger: manual
author: loops!
official: ✅ Yes
views: 1301
installs: 1210
tags: [testing, visual, playwright, ui]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/visual-regression-until-match](https://loops.elorm.xyz/loops/visual-regression-until-match)

## Description

Run Playwright or Percy visual snapshots on UI changes; fix unintended diffs until baselines match intentionally.

## Goal

visual regression suite passes with intentional UI only

## Stats

- **Trigger:** manual
- **Max Iterations:** 6
- **Check Command:** `npx playwright test --grep @visual`
- **Exit Condition:** visual tests exit 0

## Steps

### 1. Run visual tests

Run visual regression tests. List screenshots that differ from baseline.
```bash
npx playwright test --grep @visual
```

### 2. Fix or approve

If diffs are bugs, fix CSS/markup. If intentional, update snapshots.


## Kickoff Prompt

```
Start the "Visual Regression Until Match" loop.

Goal: visual regression suite passes with intentional UI only
Max iterations: 6
Between iterations run: npx playwright test --grep @visual
Exit when: visual tests exit 0

Step 1: Run visual tests. Fix unintended UI diffs; update baselines only for deliberate design changes.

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

- **Best For:** Cursor
- **All:** Cursor

---

> Source: [https://loops.elorm.xyz/loops/visual-regression-until-match](https://loops.elorm.xyz/loops/visual-regression-until-match)
