---
title: "Migration Until Applied"
slug: migration-until-applied
category: Database
trigger: manual
author: loops!
official: ✅ Yes
views: 1642
installs: 1647
tags: [database, prisma, migrations]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/migration-until-applied](https://loops.elorm.xyz/loops/migration-until-applied)

## Description

Run database migrations, fix schema issues, and loop until migrations apply cleanly in dev.

## Goal

all database migrations apply cleanly

## Stats

- **Trigger:** manual
- **Max Iterations:** 6
- **Check Command:** `npx prisma migrate status`
- **Exit Condition:** migrate status shows no pending failures

## Steps

### 1. Run migrations

Apply pending migrations with the project's migration command.
```bash
npx prisma migrate dev
```

### 2. Fix schema errors

If migration fails, fix schema or SQL.

### 3. Verify

Confirm migration history is consistent.
```bash
npx prisma migrate status
```


## Kickoff Prompt

```
Start the "Migration Until Applied" loop.

Goal: all database migrations apply cleanly
Max iterations: 6
Between iterations run: npx prisma migrate status
Exit when: migrate status shows no pending failures

Step 1: Run migrations. Fix schema or SQL errors, then repeat until status is clean.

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

> Source: [https://loops.elorm.xyz/loops/migration-until-applied](https://loops.elorm.xyz/loops/migration-until-applied)
