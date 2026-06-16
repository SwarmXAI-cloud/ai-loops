---
title: "Ralph Story Executor"
slug: ralph-story-executor
category: Automation
trigger: manual
author: loops!
official: ✅ Yes
views: 1335
installs: 1581
tags: [ralph, automation, prd, fresh-context]
agents: [Cursor, Claude Code, Codex]
---

## Source
[https://loops.elorm.xyz/loops/ralph-story-executor](https://loops.elorm.xyz/loops/ralph-story-executor)

## Description

Fresh-context loop: pick one incomplete story from prd.json, implement it, run backpressure checks, commit, and update progress before the next iteration.

## Goal

every story in .ralph/prd.json has passes: true

## Stats

- **Trigger:** manual
- **Max Iterations:** 20
- **Check Command:** `npm test && npm run lint && npm run build`
- **Exit Condition:** no stories remain with passes: false

## Steps

### 1. Read state

Read .ralph/prd.json and .ralph/progress.md.

### 2. Implement one story

Implement exactly one user story with minimal scope.

### 3. Run backpressure

Run test, lint, and build commands. Fix failures before committing.
```bash
npm test && npm run lint && npm run build
```

### 4. Commit and record

Commit with a story-scoped message. Set passes: true in prd.json.


## Kickoff Prompt

```
Start the "Ralph Story Executor" loop.

Goal: every story in .ralph/prd.json has passes: true
Max iterations: 20
Between iterations run: npm test && npm run lint && npm run build
Exit when: no stories remain with passes: false (respond "ALL STORIES ARE COMPLETE")

Step 1: Read .ralph/prd.json and .ralph/progress.md. Pick one incomplete story, implement it, run backpressure checks, commit, update prd.json and progress.md, then stop this iteration.

Self-pace this loop. Each iteration does exactly one story. State lives on disk, not in chat history.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Cursor, Claude Code
- **All:** Cursor, Claude Code, Codex

---

> Source: [https://loops.elorm.xyz/loops/ralph-story-executor](https://loops.elorm.xyz/loops/ralph-story-executor)
