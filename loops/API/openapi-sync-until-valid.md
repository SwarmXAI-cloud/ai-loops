---
title: "OpenAPI Sync Until Valid"
slug: openapi-sync-until-valid
category: API
trigger: manual
author: loops!
official: ✅ Yes
views: 1642
installs: 1914
tags: [api, openapi, docs]
agents: [Cursor]
---

## Source
[https://loops.elorm.xyz/loops/openapi-sync-until-valid](https://loops.elorm.xyz/loops/openapi-sync-until-valid)

## Description

Keep openapi.yaml valid and in sync with route handlers — lint the spec and fix drift each pass.

## Goal

openapi.yaml lints clean and matches implemented routes

## Stats

- **Trigger:** manual
- **Max Iterations:** 8
- **Check Command:** `npx @redocly/cli lint openapi.yaml`
- **Exit Condition:** OpenAPI lint exits 0

## Steps

### 1. Lint OpenAPI

Validate openapi.yaml with spectral or swagger-cli.
```bash
npx @redocly/cli lint openapi.yaml
```

### 2. Sync handlers

Update route handlers or the spec so documented paths and schemas match reality.


## Kickoff Prompt

```
Start the "OpenAPI Sync Until Valid" loop.

Goal: openapi.yaml lints clean and matches implemented routes
Max iterations: 8
Between iterations run: npx @redocly/cli lint openapi.yaml
Exit when: OpenAPI lint exits 0

Step 1: Lint openapi.yaml. Fix spec errors and handler drift until lint passes.

Self-pace this loop.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor
- **All:** Cursor

---

> Source: [https://loops.elorm.xyz/loops/openapi-sync-until-valid](https://loops.elorm.xyz/loops/openapi-sync-until-valid)
