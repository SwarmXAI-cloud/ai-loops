---
title: "Deploy Verification Loop"
slug: deploy-verification-loop
category: DevOps
trigger: interval
author: loops!
official: ✅ Yes
views: 1636
installs: 1888
tags: [deploy, devops, smoke-test]
agents: [Codex, Cursor, Claude Code]
---

## Source
[https://loops.elorm.xyz/loops/deploy-verification-loop](https://loops.elorm.xyz/loops/deploy-verification-loop)

## Description

On an interval, hit health and smoke endpoints after a deploy until all checks return healthy responses.

## Goal

all post-deploy health and smoke endpoints return success

## Stats

- **Trigger:** interval
- **Max Iterations:** 8
- **Check Command:** `curl -fsS <your-health-url>`
- **Exit Condition:** every configured endpoint succeeds

## Steps

### 1. Check health endpoints

Curl configured health/smoke URLs.
```bash
curl -fsS https://your-app.example/health
```

### 2. Investigate failures

If any endpoint fails, check recent deploy logs.

### 3. Re-verify

Re-run health checks after fixes.


## Kickoff Prompt

```
/loop 15m Start the "Deploy Verification Loop".

Goal: all post-deploy health and smoke endpoints return success.
Max iterations: 8.
Between iterations run: curl -fsS <your-health-url>
Exit when: every configured endpoint succeeds.

Step 1: Hit health/smoke URLs. If any fail, inspect deploy logs and fix or escalate.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Codex, Cursor
- **All:** Codex, Cursor, Claude Code

---

> Source: [https://loops.elorm.xyz/loops/deploy-verification-loop](https://loops.elorm.xyz/loops/deploy-verification-loop)
