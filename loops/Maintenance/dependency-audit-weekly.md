---
title: "Dependency Audit Weekly"
slug: dependency-audit-weekly
category: Maintenance
trigger: interval
author: loops!
official: ✅ Yes
views: 1707
installs: 1208
tags: [dependencies, maintenance, security]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/dependency-audit-weekly](https://loops.elorm.xyz/loops/dependency-audit-weekly)

## Description

Weekly loop to check outdated dependencies, propose safe upgrades, and open a summary.

## Goal

deliver a weekly dependency audit summary

## Stats

- **Trigger:** interval
- **Max Iterations:** N/A
- **Check Command:** `npm outdated || true`
- **Exit Condition:** summary is posted with recommended upgrades

## Steps

### 1. List outdated packages

Run npm outdated and summarize major vs patch updates.
```bash
npm outdated || true
```

### 2. Propose upgrades

Recommend safe upgrades. Flag breaking changes.


## Kickoff Prompt

```
/loop 7d Start the "Dependency Audit Weekly" loop.

Goal: deliver a weekly dependency audit summary.
Between iterations run: npm outdated || true
Exit when: summary is posted with recommended upgrades.

Step 1: Run npm outdated, categorize updates, and propose a safe upgrade plan.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code, Cursor
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/dependency-audit-weekly](https://loops.elorm.xyz/loops/dependency-audit-weekly)
