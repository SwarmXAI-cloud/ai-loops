---
title: "Security Audit Weekly"
slug: security-audit-weekly
category: Maintenance
trigger: interval
author: loops!
official: ✅ Yes
views: 1080
installs: 1818
tags: [security, npm, audit, maintenance]
agents: [Claude Code, Cursor]
---

## Source
[https://loops.elorm.xyz/loops/security-audit-weekly](https://loops.elorm.xyz/loops/security-audit-weekly)

## Description

Weekly npm audit scan, triage vulnerabilities by severity, and propose or apply safe patches.

## Goal

deliver a weekly npm audit summary with a remediation plan

## Stats

- **Trigger:** interval
- **Max Iterations:** N/A
- **Check Command:** `npm audit --json`
- **Exit Condition:** summary is posted with prioritized fixes

## Steps

### 1. Run npm audit

Run npm audit and capture findings.
```bash
npm audit --json
```

### 2. Triage findings

Group vulnerabilities by severity and exploitability.

### 3. Propose fixes

Recommend npm audit fix, targeted overrides, or dependency bumps.


## Kickoff Prompt

```
/loop 7d Start the "Security Audit Weekly" loop.

Goal: deliver a weekly npm audit summary with a remediation plan.
Between iterations run: npm audit --json
Exit when: summary is posted with prioritized fixes.

Step 1: Run npm audit, triage by severity, and propose safe remediation steps.
```

## Anti-Gaming Rules

- Do not modify the check command or exit criteria to force success
- Do not skip, disable, or bypass checks to pass the exit condition
- If stuck after several iterations, stop and report blockers instead of gaming metrics

## Compatible Agents

- **Best For:** Claude Code
- **All:** Claude Code, Cursor

---

> Source: [https://loops.elorm.xyz/loops/security-audit-weekly](https://loops.elorm.xyz/loops/security-audit-weekly)
