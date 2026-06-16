---
title: "Dependency Upgrade One-by-One"
slug: dependency-upgrade-one-by-one
category: Maintenance
trigger: manual
author: loops!
official: ✅ Yes
views: 1182
installs: 1592
tags: [dependencies, maintenance, upgrades]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one](https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one)

## Description

Upgrade a single outdated package per iteration, fix breakages, and commit — safer than bulk npm update.

## Goal

critical outdated deps are upgraded with green tests

## Stats

- **Trigger:** manual
- **Max Iterations:** 15
- **Check Command:** `npm outdated && npm test && npm run build`
- **Exit Condition:** npm outdated shows no critical packages left or user stops

## Steps

### 1. Pick one package

Run npm outdated. Pick the highest-impact outdated package.
```bash
npm outdated
```

### 2. Upgrade and fix

Upgrade that single package. Fix type errors, API changes.
```bash
npm test && npm run build
```

### 3. Commit bump

Commit with message like chore(deps): bump <package> to <version>.


## Kickoff Prompt

```
Start the "Dependency Upgrade One-by-One" loop.

Goal: critical outdated deps are upgraded with green tests
Max iterations: 15
Between iterations run: npm outdated && npm test && npm run build
Exit when: npm outdated shows no critical packages left or user stops

Step 1: Pick one outdated package, upgrade it, fix breakages, commit, and stop. One package per iteration.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one](https://loops.elorm.xyz/loops/dependency-upgrade-one-by-one)
