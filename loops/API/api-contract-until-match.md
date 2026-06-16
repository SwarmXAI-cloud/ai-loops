---
title: "API Contract Until Match"
slug: api-contract-until-match
category: API
trigger: manual
author: loops!
official: ✅ Yes
views: 1732
installs: 1551
tags: [api, openapi, contract-testing]
agents: [Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/api-contract-until-match](https://loops.elorm.xyz/loops/api-contract-until-match)

## Description

Loop until API responses match the OpenAPI or JSON Schema contract — catch drift between docs and implementation.

## Goal

API implementation matches the published contract

## Stats

- **Trigger:** manual
- **Max Iterations:** 10
- **Check Command:** `npm run test:contract`
- **Exit Condition:** contract test suite exits 0

## Steps

### 1. Run contract tests

Run contract tests against openapi.yaml or schema fixtures.
```bash
npm run test:contract
```

### 2. Fix implementation or spec

Fix the smallest change: update handler types or correct the spec.


## Kickoff Prompt

```
Start the "API Contract Until Match" loop.

Goal: API implementation matches the published contract
Max iterations: 10
Between iterations run: npm run test:contract
Exit when: contract test suite exits 0

Step 1: Run contract tests. Fix each schema/response mismatch with minimal diffs, then re-run.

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

> Source: [https://loops.elorm.xyz/loops/api-contract-until-match](https://loops.elorm.xyz/loops/api-contract-until-match)
