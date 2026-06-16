---
title: "A11y Audit Until Clean"
slug: a11y-audit-until-clean
category: Quality
trigger: manual
author: loops!
official: ✅ Yes
views: 1707
installs: 1500
tags: [a11y, quality, frontend]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/a11y-audit-until-clean](https://loops.elorm.xyz/loops/a11y-audit-until-clean)

## Description

Run automated accessibility checks on changed routes, fix violations, and repeat until the audit is clean.

## Goal

zero serious accessibility violations on changed UI

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npm run test:a11y`
- **Exit Condition:** a11y audit exits 0

## Steps

### 1. Run a11y audit

Run axe, pa11y, or eslint-plugin-jsx-a11y on changed pages.
```bash
npm run test:a11y
```

### 2. Fix violations

Fix labels, contrast, focus order, and ARIA roles. Prefer semantic HTML over aria hacks.


## Kickoff Prompt

```
Start the "A11y Audit Until Clean" loop.

Goal: zero serious accessibility violations on changed UI
Max iterations: 8
Between iterations run: npm run test:a11y
Exit when: a11y audit exits 0

Step 1: Run the a11y audit on changed routes. Fix each violation, prioritizing keyboard and screen reader issues.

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

> Source: [https://loops.elorm.xyz/loops/a11y-audit-until-clean](https://loops.elorm.xyz/loops/a11y-audit-until-clean)
