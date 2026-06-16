#!/usr/bin/env python3
"""Generate all 40 loops as markdown files (EN + CN)."""
import os

BASE = "/Users/chenhua/dev/project/myproject/ai-loops/loops"

TEMPLATE_EN = """---
title: "{title}"
slug: {slug}
category: {category}
trigger: {trigger}
author: {author}
official: {official_str}
views: {views}
installs: {installs}
tags: [{tags}]
agents: [{agents}]
---

## Source
[{source}]({source})

## Description

{desc}

## Goal

{goal}

## Stats

- **Trigger:** {trigger}
- **Max Iterations:** {max_iter}
- **Check Command:** `{check_cmd}`
- **Exit Condition:** {exit_cond}

## Steps

{steps}

## Kickoff Prompt

```
{kickoff}
```

## Anti-Gaming Rules

{rules}

## Compatible Agents

- **Best For:** {best_for}
- **All:** {agents_all}

---

> Source: [{source}]({source})
"""

TEMPLATE_CN = """---
title: "{title_cn}"
slug: {slug}-cn
category: {category}
trigger: {trigger}
author: {author}
official: {official_str}
views: {views}
installs: {installs}
tags: [{tags}]
agents: [{agents}]
---

## 来源
[{source}]({source})

## 描述

{desc_cn}

## 目标

{goal_cn}

## 统计

- **触发方式：** {trigger_cn}
- **最大迭代：** {max_iter}
- **检查命令：** `{check_cmd}`
- **退出条件：** {exit_cond_cn}

## 步骤

{steps_cn}

## 启动 Prompt

```
{kickoff_cn}
```

## 反作弊规则

{rules_cn}

## 兼容 Agent

- **最佳适配：** {best_for}
- **全部：** {agents_all}

---

> 来源: [{source}]({source})
"""

def steps_md(steps_list):
    lines = []
    for i, (name, desc, cmd) in enumerate(steps_list, 1):
        lines.append(f"### {i}. {name}\n\n{desc}")
        if cmd:
            lines.append(f"```bash\n{cmd}\n```")
        lines.append("")
    return "\n".join(lines)

def rules_md(rules_list):
    if not rules_list:
        return "None"
    return "\n".join(f"- {r}" for r in rules_list)

# All 40 loops data
LOOPS = []

def add(slug, title, title_cn, category, trigger, trigger_cn, official, views, installs,
         desc, desc_cn, goal, goal_cn, max_iter, check_cmd, exit_cond, exit_cond_cn,
         agents, best_for, tags_str, steps_en, steps_cn, kickoff, kickoff_cn,
         guardrails_en=None, guardrails_cn=None, examples_en=None, examples_cn=None,
         author="loops!"):
    if guardrails_en is None: guardrails_en = []
    if guardrails_cn is None: guardrails_cn = []
    if examples_en is None: examples_en = []
    if examples_cn is None: examples_cn = []
    
    # Default guardrails
    default_en = [
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
    ]
    default_cn = [
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子",
    ]
    
    if not guardrails_en:
        guardrails_en = default_en
    if not guardrails_cn:
        guardrails_cn = default_cn
    
    max_iter_str = str(max_iter) if max_iter else "N/A"
    agents_str = ", ".join(agents)
    best_for_str = ", ".join(best_for)
    source = f"https://loops.elorm.xyz/loops/{slug}"
    
    LOOPS.append({
        "slug": slug, "title": title, "title_cn": title_cn,
        "category": category, "trigger": trigger, "trigger_cn": trigger_cn,
        "official": official, "views": views, "installs": installs, "author": author,
        "desc": desc, "desc_cn": desc_cn,
        "goal": goal, "goal_cn": goal_cn,
        "max_iter": max_iter_str, "check_cmd": check_cmd,
        "exit_cond": exit_cond, "exit_cond_cn": exit_cond_cn,
        "agents": agents_str, "best_for": best_for_str, "tags": tags_str,
        "steps_en": steps_md(steps_en), "steps_cn": steps_md(steps_cn),
        "kickoff": kickoff, "kickoff_cn": kickoff_cn,
        "rules_en": rules_md(guardrails_en), "rules_cn": rules_md(guardrails_cn),
        "source": source,
    })


# ===== BEGIN: Add all 40 loops =====

# 1. Ship PR Until Green
add("ship-pr-until-green", "Ship PR Until Green", "PR 直到变绿再发布",
    "CI", "manual", "手动", True, 1406, 1805,
    "Implement on a branch, run tests, push, open a PR, wait for CI, and loop until checks pass and the PR is ready to merge.",
    "在分支上实现功能、运行本地测试、推送代码、打开 PR、等待 CI，循环直到所有检查通过且 PR 可合并。",
    "PR is open with all CI checks passing",
    "PR 已打开且所有 CI 检查通过",
    10, "gh pr checks",
    "all PR checks are success", "所有 PR 检查均为成功",
    ["Claude Code", "Cursor", "Codex"], ["Claude Code", "Cursor"],
    "pr, ci, ship, continuous-claude",
    [
        ("Implement and test", "Make the scoped change and run local tests.", "npm test"),
        ("Commit and push", "Commit with a clear message and push the branch.", ""),
        ("Open or update PR", "Open a PR with summary and test plan, or update existing PR.", "gh pr view --json statusCheckRollup,url"),
        ("Fix CI", "If CI fails, read logs, fix once locally, push, and re-wait.", ""),
    ],
    [
        ("实现与测试", "进行针对性修改并运行本地测试。", "npm test"),
        ("提交与推送", "用清晰的信息提交并推送分支。", ""),
        ("打开或更新 PR", "打开包含总结和测试计划的 PR，或更新已有 PR。", "gh pr view --json statusCheckRollup,url"),
        ("修复 CI", "如果 CI 失败，读取日志，本地修复一次，推送并重新等待。", ""),
    ],
    'Start the "Ship PR Until Green" loop.\n\nGoal: PR is open with all CI checks passing\nMax iterations: 10\nBetween iterations run: gh pr checks\nExit when: all PR checks are success\n\nStep 1: Implement the change, test locally, push, open PR, and fix CI until green.\n\nSelf-pace this loop.',
    '启动 "PR 直到变绿再发布" 循环。\n\n目标：PR 已打开且所有 CI 检查通过\n最大迭代：10\n迭代间命令：gh pr checks\n退出条件：所有 PR 检查均为成功\n\n步骤 1：实现变更、本地测试、推送、打开 PR，修复 CI 直到变绿。\n\n自行节奏此循环。',
)

# 2. Flaky Test Triage
add("flaky-test-triage", "Flaky Test Triage", "不稳定测试分类",
    "Testing", "manual", "手动", True, 1826, 1053,
    "Run failing tests repeatedly, classify each failure as flaky or real, and fix only confirmed regressions.",
    "反复运行失败的测试，将每个失败分类为不稳定或真实回归，仅修复确认的回归问题。",
    "classify failing tests as flaky vs real and fix only real regressions",
    "将失败测试分类为不稳定或真实回归，仅修复真实回归",
    5, "npm test -- --testPathPattern=<failing-suite>",
    "every failure is classified and real regressions are fixed or explicitly deferred",
    "每个失败都已分类，真实回归已修复或显式推迟",
    ["Claude Code", "Cursor"], ["Claude Code", "Cursor"],
    "testing, flaky, triage",
    [
        ("Run failing tests", "Run the failing test file or suite 3-5 times. Record pass/fail pattern per test.", "npm test -- --testPathPattern=<failing-suite>"),
        ("Classify failures", "Label each failure as flaky (intermittent) or real (consistent).", ""),
        ("Fix real failures", "Fix confirmed real failures with minimal changes.", ""),
        ("Confirm stability", "Re-run the suite multiple times to confirm real failures are gone.", "npm test -- --testPathPattern=<failing-suite>"),
    ],
    [
        ("运行失败测试", "运行失败测试文件或套件 3-5 次。记录每个测试的通过/失败模式。", "npm test -- --testPathPattern=<failing-suite>"),
        ("分类失败", "将每个失败标记为不稳定（间歇性）或真实（一致性）。", ""),
        ("修复真实失败", "用最小变更修复确认的真实失败。", ""),
        ("确认稳定", "多次重新运行套件，确认真实失败已消失。", "npm test -- --testPathPattern=<failing-suite>"),
    ],
    'Start the "Flaky Test Triage" loop.\n\nGoal: classify failing tests as flaky vs real and fix only real regressions\nMax iterations: 5\nBetween iterations run: npm test -- --testPathPattern=<failing-suite>\nExit when: every failure is classified and real regressions are fixed or explicitly deferred\n\nStep 1: Run the failing suite multiple times. Classify each failure, fix real ones, and document flaky behavior.\n\nSelf-pace this loop.',
    '启动 "不稳定测试分类" 循环。\n\n目标：将失败测试分类为不稳定或真实回归，仅修复真实回归\n最大迭代：5\n迭代间命令：npm test -- --testPathPattern=<failing-suite>\n退出条件：每个失败都已分类，真实回归已修复或显式推迟\n\n步骤 1：多次运行失败套件。对每个失败分类，修复真实问题，记录不稳定行为。\n\n自行节奏此循环。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        "Do not weaken, delete, or skip tests to make the suite pass",
        "Do not replace real assertions with trivial always-pass tests",
        "Prefer fixing production code over patching tests to go green",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
        "不要削弱、删除或跳过测试来让套件通过",
        "不要用琐碎的始终通过的测试替换真实断言",
        "优先修复生产代码而不是修补测试来变绿",
    ],
)

# 3. Pre-Commit Guard
add("pre-commit-guard", "Pre-Commit Guard", "提交前守卫",
    "Testing", "event", "事件触发", True, 1542, 1910,
    "Hook that runs tests before git commit commands to block commits when the suite is red.",
    "在 git commit 命令前运行测试的钩子，当测试套件为红色时阻止提交。",
    "block git commits when tests are failing",
    "在测试失败时阻止 git 提交",
    None, "npm test",
    "tests exit 0 before each commit", "每次提交前测试退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "hooks, testing, git, pre-commit",
    [
        ("Detect commit intent", "When a git commit command is about to run, pause and run the test suite first.", ""),
        ("Run tests", "Run the full test suite before allowing the commit to proceed.", "npm test"),
        ("Block or allow", "If tests fail, fix failures and re-run. Only allow the commit when tests pass.", ""),
    ],
    [
        ("检测提交意图", "当 git commit 命令即将运行时，暂停并先运行测试套件。", ""),
        ("运行测试", "在允许提交前运行完整的测试套件。", "npm test"),
        ("阻止或允许", "如果测试失败，修复失败并重新运行。仅在测试通过时才允许提交。", ""),
    ],
    'Install and run the "Pre-Commit Guard" loop.\n\nGoal: block git commits when tests are failing.\nBetween iterations run: npm test\nExit when: tests exit 0 before each commit.\n\nStep 1: Before any git commit, run tests. Fix failures before committing.',
    '安装并运行 "提交前守卫" 循环。\n\n目标：在测试失败时阻止 git 提交\n迭代间命令：npm test\n退出条件：每次提交前测试退出码为 0\n\n步骤 1：在任何 git 提交前，运行测试。提交前修复失败。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        "Do not weaken, delete, or skip tests to make the suite pass",
        "Do not replace real assertions with trivial always-pass tests",
        "Prefer fixing production code over patching tests to go green",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
        "不要削弱、删除或跳过测试来让套件通过",
        "不要用琐碎的始终通过的测试替换真实断言",
        "优先修复生产代码而不是修补测试来变绿",
    ],
)

# 4. Docs Sync After Edits
add("docs-sync-after-edits", "Docs Sync After Edits", "编辑后文档同步",
    "Maintenance", "manual", "手动", True, 1406, 1208,
    "After code changes, find affected docs and update README, API references, and inline comments to match.",
    "代码变更后，找到受影响的文档并更新 README、API 参考和内联注释以保持一致。",
    "documentation matches the current code changes",
    "文档与当前代码变更保持一致",
    3, "git diff main...HEAD --name-only",
    "all affected docs are updated and verified", "所有受影响的文档已更新并验证",
    ["Cursor"], ["Cursor"],
    "docs, maintenance, sync",
    [
        ("Identify changed areas", "Review the current diff. List public APIs, config options, and behaviors that changed.", ""),
        ("Find stale docs", "Search README, docs/, and code comments for references to changed behavior.", ""),
        ("Update documentation", "Update docs to match the code. Keep examples runnable and accurate.", ""),
        ("Verify accuracy", "Re-read updated docs against the diff. Confirm no contradictions remain.", ""),
    ],
    [
        ("识别变更区域", "审查当前 diff。列出变更的公共 API、配置选项和行为。", ""),
        ("查找过时文档", "搜索 README、docs/ 和代码注释中引用已变更行为的内容。", ""),
        ("更新文档", "更新文档以匹配代码。保持示例可运行和准确。", ""),
        ("验证准确性", "对照 diff 重新阅读更新的文档。确认没有矛盾。", ""),
    ],
    'Start the "Docs Sync After Edits" loop.\n\nGoal: documentation matches the current code changes\nMax iterations: 3\nBetween iterations run: git diff main...HEAD --name-only\nExit when: all affected docs are updated and verified\n\nStep 1: Review the diff, find stale docs, update them, and verify accuracy.\n\nSelf-pace this loop.',
    '启动 "编辑后文档同步" 循环。\n\n目标：文档与当前代码变更保持一致\n最大迭代：3\n迭代间命令：git diff main...HEAD --name-only\n退出条件：所有受影响的文档已更新并验证\n\n步骤 1：审查 diff，查找过时文档，更新它们，验证准确性。\n\n自行节奏此循环。',
)

# 5. Guardrails Learning Loop
add("guardrails-learning-loop", "Guardrails Learning Loop", "护栏学习循环",
    "Automation", "manual", "手动", True, 2070, 1713,
    "When a check fails twice the same way, append a guardrail sign to .ralph/guardrails.md so the next iteration avoids repeating it.",
    "当检查以相同方式失败两次时，将护栏标志追加到 .ralph/guardrails.md，使下一次迭代避免重复。",
    "tests and lint pass without repeating prior failure patterns",
    "测试和 lint 通过，不重复之前的失败模式",
    12, "npm test && npm run lint",
    "all checks pass", "所有检查通过",
    ["Cursor", "Claude Code", "Codex"], ["Cursor", "Claude Code"],
    "ralph, guardrails, learning",
    [
        ("Read guardrails", "Read .ralph/guardrails.md before any work. Treat each sign as a hard constraint.", ""),
        ("Run checks", "Run the project's backpressure commands.", "npm test && npm run lint"),
        ("Record failure sign", "If the same error occurred before, append a concise sign to guardrails.md.", ""),
        ("Fix with guardrails", "Apply a fix that respects all guardrail signs.", ""),
    ],
    [
        ("读取护栏", "在任何工作前读取 .ralph/guardrails.md。将每个标志视为硬约束。", ""),
        ("运行检查", "运行项目的反向压力命令。", "npm test && npm run lint"),
        ("记录失败标志", "如果之前发生过相同错误，将简洁标志追加到 guardrails.md。", ""),
        ("用护栏修复", "应用尊重所有护栏标志的修复。", ""),
    ],
    'Start the "Guardrails Learning Loop" loop.\n\nGoal: tests and lint pass without repeating prior failure patterns\nMax iterations: 12\nBetween iterations run: npm test && npm run lint\nExit when: all checks pass\n\nStep 1: Read .ralph/guardrails.md, run checks, and if a failure repeats, add a sign before fixing.\n\nSelf-pace this loop.',
    '启动 "护栏学习循环" 循环。\n\n目标：测试和 lint 通过，不重复之前的失败模式\n最大迭代：12\n迭代间命令：npm test && npm run lint\n退出条件：所有检查通过\n\n步骤 1：读取 .ralph/guardrails.md，运行检查，如果失败重复，在修复前添加标志。\n\n自行节奏此循环。',
)

# 6. Post-Merge Regression Guard
add("post-merge-regression-guard", "Post-Merge Regression Guard", "合并后回归守卫",
    "Testing", "event", "事件触发", True, 1560, 1596,
    "Hook that runs smoke tests after git merge or rebase to catch integration regressions immediately.",
    "在 git merge 或 rebase 后运行冒烟测试的钩子，立即捕获集成回归问题。",
    "smoke tests pass immediately after every merge or rebase",
    "每次 merge 或 rebase 后冒烟测试立即通过",
    None, "npm run test:smoke",
    "smoke suite exits 0", "冒烟测试退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "hooks, testing, git, merge",
    [
        ("Detect merge", "Confirm a merge or rebase just completed. Identify affected areas from the diff stat.", ""),
        ("Run smoke suite", "Run the fast smoke test suite. Fix any failures before starting new feature work.", "npm run test:smoke"),
    ],
    [
        ("检测合并", "确认刚刚完成了 merge 或 rebase。从 diff 统计中识别受影响区域。", ""),
        ("运行冒烟套件", "运行快速冒烟测试套件。在开始新功能工作前修复任何失败。", "npm run test:smoke"),
    ],
    'Install and run the "Post-Merge Regression Guard" loop.\n\nGoal: smoke tests pass immediately after every merge or rebase.\nBetween iterations run: npm run test:smoke\nExit when: smoke suite exits 0.\n\nStep 1: After a merge, run smoke tests. Fix regressions before continuing other work.',
    '安装并运行 "合并后回归守卫" 循环。\n\n目标：每次 merge 或 rebase 后冒烟测试立即通过\n迭代间命令：npm run test:smoke\n退出条件：冒烟测试退出码为 0\n\n步骤 1：合并后，运行冒烟测试。在继续其他工作前修复回归。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        "Do not weaken, delete, or skip tests to make the suite pass",
        "Do not replace real assertions with trivial always-pass tests",
        "Prefer fixing production code over patching tests to go green",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
        "不要削弱、删除或跳过测试来让套件通过",
        "不要用琐碎的始终通过的测试替换真实断言",
        "优先修复生产代码而不是修补测试来变绿",
    ],
)

# 7. npm Audit Fix Loop
add("npm-audit-fix-loop", "npm Audit Fix Loop", "npm 审计修复循环",
    "Security", "manual", "手动", True, 1707, 1810,
    "Fix high/critical npm audit findings one at a time with test verification — not a blind npm audit fix --force.",
    "逐个修复高/严重 npm 审计发现，附带测试验证——不是盲目地 npm audit fix --force。",
    "no high or critical npm audit vulnerabilities",
    "没有高或严重的 npm 审计漏洞",
    10, "npm audit --audit-level=high && npm test",
    "npm audit reports no high/critical issues", "npm audit 报告没有高/严重问题",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "security, npm, audit",
    [
        ("List vulnerabilities", "Run npm audit --json. Pick the highest severity fixable issue (one at a time).", "npm audit --audit-level=high"),
        ("Apply safe fix", "Use npm audit fix for that advisory or bump the direct dependency.", "npm test"),
    ],
    [
        ("列出漏洞", "运行 npm audit --json。选择最高严重级别的可修复问题（一次一个）。", "npm audit --audit-level=high"),
        ("应用安全修复", "对该公告使用 npm audit fix 或更新直接依赖版本。", "npm test"),
    ],
    'Start the "npm Audit Fix Loop" loop.\n\nGoal: no high or critical npm audit vulnerabilities\nMax iterations: 10\nBetween iterations run: npm audit --audit-level=high && npm test\nExit when: npm audit reports no high/critical issues\n\nStep 1: Pick one high/critical advisory, apply the safest fix, run tests, and repeat.\n\nSelf-pace this loop.',
    '启动 "npm 审计修复循环" 循环。\n\n目标：没有高或严重的 npm 审计漏洞\n最大迭代：10\n迭代间命令：npm audit --audit-level=high && npm test\n退出条件：npm audit 报告没有高/严重问题\n\n步骤 1：选择一个高/严重公告，应用最安全的修复，运行测试，重复。\n\n自行节奏此循环。',
)

# 8. Post-Edit Test Guard
add("post-edit-test-guard", "Post-Edit Test Guard", "编辑后测试守卫",
    "Testing", "event", "事件触发", True, 1305, 1288,
    "Hook-based loop that runs related tests after file edits to catch regressions early.",
    "基于钩子的循环，在文件编辑后运行相关测试以尽早捕获回归。",
    "after each batch of file edits, related tests must pass before continuing",
    "每批文件编辑后，相关测试必须通过才能继续",
    None, "npm test -- --findRelatedTests <edited files>",
    "related tests exit 0", "相关测试退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "hooks, testing, regression",
    [
        ("Detect edited files", "Identify which source files were edited in the last turn.", ""),
        ("Run related tests", "Run the smallest relevant test subset for edited files.", "npm test -- --findRelatedTests"),
    ],
    [
        ("检测编辑文件", "识别上一轮中编辑了哪些源文件。", ""),
        ("运行相关测试", "运行编辑文件的最小子集相关测试。", "npm test -- --findRelatedTests"),
    ],
    'Install and run the "Post-Edit Test Guard" loop.\n\nGoal: after each batch of file edits, related tests must pass before continuing.\nBetween iterations run: npm test -- --findRelatedTests <edited files>\nExit when: related tests exit 0.\n\nStep 1: After edits, run related tests. If they fail, fix before making more changes.',
    '安装并运行 "编辑后测试守卫" 循环。\n\n目标：每批文件编辑后，相关测试必须通过才能继续\n迭代间命令：npm test -- --findRelatedTests <edited files>\n退出条件：相关测试退出码为 0\n\n步骤 1：编辑后，运行相关测试。如果失败，在继续修改前修复。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        "Do not weaken, delete, or skip tests to make the suite pass",
        "Do not replace real assertions with trivial always-pass tests",
        "Prefer fixing production code over patching tests to go green",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
        "不要削弱、删除或跳过测试来让套件通过",
        "不要用琐碎的始终通过的测试替换真实断言",
        "优先修复生产代码而不是修补测试来变绿",
    ],
)

# 9. A11y Audit Until Clean
add("a11y-audit-until-clean", "A11y Audit Until Clean", "无障碍审计直到干净",
    "Quality", "manual", "手动", True, 1707, 1500,
    "Run automated accessibility checks on changed routes, fix violations, and repeat until the audit is clean.",
    "在变更的路由上运行自动化无障碍检查，修复违规，重复直到审计干净。",
    "zero serious accessibility violations on changed UI",
    "变更的 UI 上没有严重的无障碍违规",
    8, "npm run test:a11y",
    "a11y audit exits 0", "无障碍审计退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "a11y, quality, frontend",
    [
        ("Run a11y audit", "Run axe, pa11y, or eslint-plugin-jsx-a11y on changed pages.", "npm run test:a11y"),
        ("Fix violations", "Fix labels, contrast, focus order, and ARIA roles. Prefer semantic HTML over aria hacks.", ""),
    ],
    [
        ("运行无障碍审计", "在变更页面上运行 axe、pa11y 或 eslint-plugin-jsx-a11y。", "npm run test:a11y"),
        ("修复违规", "修复标签、对比度、焦点顺序和 ARIA 角色。优先使用语义 HTML 而非 aria 技巧。", ""),
    ],
    'Start the "A11y Audit Until Clean" loop.\n\nGoal: zero serious accessibility violations on changed UI\nMax iterations: 8\nBetween iterations run: npm run test:a11y\nExit when: a11y audit exits 0\n\nStep 1: Run the a11y audit on changed routes. Fix each violation, prioritizing keyboard and screen reader issues.\n\nSelf-pace this loop.',
    '启动 "无障碍审计直到干净" 循环。\n\n目标：变更的 UI 上没有严重的无障碍违规\n最大迭代：8\n迭代间命令：npm run test:a11y\n退出条件：无障碍审计退出码为 0\n\n步骤 1：在变更路由上运行无障碍审计。修复每个违规，优先处理键盘和屏幕阅读器问题。\n\n自行节奏此循环。',
)

# 10. PR Self-Review
add("pr-self-review", "PR Self-Review", "PR 自我审查",
    "Review", "manual", "手动", True, 1982, 1820,
    "Review your own diff like a senior reviewer, fix issues, and repeat for three passes before opening the PR.",
    "像高级审查者一样审查自己的 diff，修复问题，在进行三次审查通过后再打开 PR。",
    "three clean self-review passes on the current diff",
    "当前 diff 完成三次干净的自我审查",
    3, "git diff main...HEAD",
    "three passes complete with no critical findings", "三次审查通过，无严重发现",
    ["Claude Code", "Cursor"], ["Claude Code", "Cursor"],
    "review, pr, quality",
    [
        ("Review diff", "Review the current branch diff. List bugs, edge cases, naming issues, and missing tests.", ""),
        ("Address findings", "Fix the highest-severity findings from the review with minimal scope.", ""),
        ("Re-review", "Review the updated diff and confirm prior findings are resolved.", ""),
    ],
    [
        ("审查 diff", "审查当前分支 diff。列出 bug、边界情况、命名问题和缺失的测试。", ""),
        ("处理发现", "用最小范围修复审查中最严重的发现。", ""),
        ("重新审查", "审查更新后的 diff 并确认之前的发现已解决。", ""),
    ],
    'Start the "PR Self-Review" loop.\n\nGoal: three clean self-review passes on the current diff\nMax iterations: 3\nBetween iterations run: git diff main...HEAD\nExit when: three passes complete with no critical findings\n\nStep 1: Review the diff like a senior reviewer. Fix findings, then re-review.\n\nSelf-pace this loop.',
    '启动 "PR 自我审查" 循环。\n\n目标：当前 diff 完成三次干净的自我审查\n最大迭代：3\n迭代间命令：git diff main...HEAD\n退出条件：三次审查通过，无严重发现\n\n步骤 1：像高级审查者一样审查 diff。修复发现，然后重新审查。\n\n自行节奏此循环。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
    ],
)

# 11. Test Until Green
add("test-until-green", "Test Until Green", "测试直到变绿",
    "Testing", "manual", "手动", True, 1689, 1277,
    "Run your test suite, fix the smallest root cause on failure, and repeat until every test passes.",
    "运行测试套件，在失败时修复最小的根本原因，重复直到每个测试通过。",
    "all tests pass",
    "所有测试通过",
    10, "npm test",
    "tests exit 0", "测试退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "testing, tdd, ci",
    [
        ("Run tests", "Run the project test command and capture failures.", "npm test"),
        ("Fix failures", "Fix the smallest root cause for the current failing tests.", ""),
        ("Re-run tests", "Run tests again and verify progress toward zero failures.", "npm test"),
    ],
    [
        ("运行测试", "运行项目测试命令并捕获失败。", "npm test"),
        ("修复失败", "修复当前失败测试的最小的根本原因。", ""),
        ("重新运行测试", "再次运行测试并验证向零失败的进展。", "npm test"),
    ],
    'Start the "Test Until Green" loop.\n\nGoal: all tests pass\nMax iterations: 10\nBetween iterations run: npm test\nExit when: tests exit 0\n\nStep 1: Run tests. If there are failures, fix the smallest root cause, then repeat.\n\nSelf-pace this loop.',
    '启动 "测试直到变绿" 循环。\n\n目标：所有测试通过\n最大迭代：10\n迭代间命令：npm test\n退出条件：测试退出码为 0\n\n步骤 1：运行测试。如果有失败，修复最小的根本原因，然后重复。\n\n自行节奏此循环。',
    guardrails_en=[
        "Do not modify the check command or exit criteria to force success",
        "Do not skip, disable, or bypass checks to pass the exit condition",
        "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        "Do not weaken, delete, or skip tests to make the suite pass",
        "Do not replace real assertions with trivial always-pass tests",
        "Prefer fixing production code over patching tests to go green",
    ],
    guardrails_cn=[
        "不要修改检查命令或退出条件来强制成功",
        "不要跳过、禁用或绕过检查来满足退出条件",
        "如果在多次迭代后卡住，停下来报告阻塞问题",
        "不要削弱、删除或跳过测试来让套件通过",
        "不要用琐碎的始终通过的测试替换真实断言",
        "优先修复生产代码而不是修补测试来变绿",
    ],
)

# 12. CI Failure Watcher
add("ci-failure-watcher", "CI Failure Watcher", "CI 失败监视器",
    "CI", "interval", "间隔触发(5m)", True, 1806, 1107,
    "Poll CI on an interval, investigate failures when checks go red, and push fixes until green.",
    "按间隔轮询 CI，在检查变红时调查失败，推送修复直到变绿。",
    "latest CI run on this branch is green",
    "此分支的最新 CI 运行为绿色",
    12, "gh run list --branch $(git branch --show-current) --limit 1",
    "latest run conclusion is success", "最新运行结论为成功",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"],
    "ci, github, devops",
    [
        ("Check CI status", "Check the latest CI run for the current branch using gh CLI.", "gh run list --branch $(git branch --show-current) --limit 1"),
        ("Investigate failure", "If CI failed, read logs, identify the root cause, and apply the smallest fix.", ""),
        ("Verify locally", "Run the failing CI step locally before pushing again.", ""),
    ],
    [
        ("检查 CI 状态", "使用 gh CLI 检查当前分支的最新 CI 运行。", "gh run list --branch $(git branch --show-current) --limit 1"),
        ("调查失败", "如果 CI 失败，读取日志，识别根本原因，应用最小修复。", ""),
        ("本地验证", "在再次推送前本地运行失败的 CI 步骤。", ""),
    ],
    '/loop 5m Start the "CI Failure Watcher" loop.\n\nGoal: latest CI run on this branch is green.\nMax iterations: 12.\nBetween iterations run: gh run list --branch $(git branch --show-current) --limit 1\nExit when: latest run conclusion is success.\n\nStep 1: Check CI status. If failed, read logs, fix root cause, verify locally, and push if needed.',
    '/loop 5m 启动 "CI 失败监视器" 循环。\n\n目标：此分支的最新 CI 运行为绿色\n最大迭代：12\n迭代间命令：gh run list --branch $(git branch --show-current) --limit 1\n退出条件：最新运行结论为成功\n\n步骤 1：检查 CI 状态。如果失败，读取日志，修复根本原因，本地验证，必要时推送。',
)

# ===== ADD remaining 28 loops in a compact batch =====
for slug, title, title_cn, category, trigger, trigger_cn, official, views, installs, \
    desc, desc_cn, goal, goal_cn, max_iter, check_cmd, exit_cond, exit_cond_cn, \
    agents, best_for, tags, steps_en, steps_cn, kickoff, kickoff_cn in [
    
    # 13. Coverage Until Threshold
    ("coverage-until-threshold", "Coverage Until Threshold", "覆盖率直到阈值",
     "Testing", "manual", "手动", True, 1797, 1859,
     "Add focused tests until coverage meets your threshold (e.g. 80%), without changing production behavior unnecessarily.",
     "添加针对性测试，直到覆盖率达到阈值（如 80%），不必要不改变生产行为。",
     "coverage meets the target threshold (default 80%) with all tests passing",
     "覆盖率满足目标阈值（默认 80%）且所有测试通过", 12, "npm test -- --coverage",
     "coverage threshold is met and tests exit 0", "覆盖率阈值满足且测试退出码为 0",
     ["Claude Code", "Cursor"], ["Claude Code", "Cursor"], "coverage, testing, quality",
     [("Measure coverage","Run tests with coverage reporting enabled.","npm test -- --coverage"),("Add tests","Write the smallest tests needed to cover uncovered branches.",""),("Re-measure","Re-run coverage and confirm threshold is met.","npm test -- --coverage")],
     [("测量覆盖率","启用覆盖率报告运行测试。","npm test -- --coverage"),("添加测试","编写覆盖未覆盖分支的最小测试。",""),("重新测量","重新运行覆盖率并确认满足阈值。","npm test -- --coverage")],
     'Start the "Coverage Until Threshold" loop.\n\nGoal: coverage meets the target threshold (default 80%) with all tests passing\nMax iterations: 12\nBetween iterations run: npm test -- --coverage\nExit when: coverage threshold is met and tests exit 0\n\nStep 1: Run coverage. Add focused tests for the biggest uncovered gaps, then repeat.\n\nSelf-pace this loop.',
     '启动 "覆盖率直到阈值" 循环。\n\n目标：覆盖率满足目标阈值（默认 80%）且所有测试通过\n最大迭代：12\n迭代间命令：npm test -- --coverage\n退出条件：覆盖率阈值满足且测试退出码为 0\n\n步骤 1：运行覆盖率。为最大的未覆盖缺口添加针对性测试，然后重复。\n\n自行节奏此循环。'),

    # 14. Bundle Size Budget
    ("bundle-size-budget", "Bundle Size Budget", "包大小预算",
     "Performance", "manual", "手动", True, 1708, 1413,
     "Ship features without bloating the client bundle — loop until size checks pass under your budget threshold.",
     "发布功能时不会膨胀客户端包——循环直到大小检查在预算阈值内通过。",
     "client bundle stays under the size-limit budget",
     "客户端包保持在大小限制预算内", 6, "npm run build && npm run size-limit",
     "size-limit exits 0", "size-limit 退出码为 0",
     ["Cursor"], ["Cursor"], "performance, bundle, frontend",
     [("Measure bundle","Run the production build and bundle size check.","npm run build && npm run size-limit"),("Trim or lazy-load","If over budget: dynamic-import heavy modules, remove unused deps, or split routes.","")],
     [("测量包","运行生产构建和包大小检查。","npm run build && npm run size-limit"),("修剪或懒加载","如果超预算：动态导入重模块，移除未使用的依赖，或拆分路由。","")],
     'Start the "Bundle Size Budget" loop.\n\nGoal: client bundle stays under the size-limit budget\nMax iterations: 6\nBetween iterations run: npm run build && npm run size-limit\nExit when: size-limit exits 0\n\nStep 1: Build and measure bundle size. If over budget, lazy-load or trim deps until size-limit passes.\n\nSelf-pace this loop.',
     '启动 "包大小预算" 循环。\n\n目标：客户端包保持在大小限制预算内\n最大迭代：6\n迭代间命令：npm run build && npm run size-limit\n退出条件：size-limit 退出码为 0\n\n步骤 1：构建并测量包大小。如果超预算，懒加载或修剪依赖直到通过。\n\n自行节奏此循环。'),

    # 15. Reflexion Debug Loop
    ("reflexion-debug-loop", "Reflexion Debug Loop", "反思调试循环",
     "Debugging", "manual", "手动", True, 1340, 1198,
     "On each failed repro attempt, write a short reflection to disk, then retry with that memory — avoids repeating the same wrong fix.",
     "在每次失败的重现尝试后，将简短反思写入磁盘，然后带着该记忆重试——避免重复相同的错误修复。",
     "the failing test or repro passes",
     "失败的测试或重现通过", 8, "npm test -- --testNamePattern=<failing-test>",
     "the repro test exits 0", "重现测试退出码为 0",
     ["Claude Code", "Cursor"], ["Claude Code", "Cursor"], "debugging, reflexion, memory",
     [("Reproduce bug","Run the minimal repro steps or failing test.","npm test -- --testNamePattern=<failing-test>"),("Reflect on failure","Append to .loops/reflexion.md: what you tried, what failed.",""),("Apply targeted fix","Read reflexion.md. Apply a different fix than prior attempts.","")],
     [("重现 bug","运行最小重现步骤或失败测试。","npm test -- --testNamePattern=<failing-test>"),("反思失败","附加到 .loops/reflexion.md：你尝试了什么，什么失败了。",""),("应用针对性修复","读取 reflexion.md。应用与之前尝试不同的修复。","")],
     'Start the "Reflexion Debug Loop" loop.\n\nGoal: the failing test or repro passes\nMax iterations: 8\nBetween iterations run: npm test -- --testNamePattern=<failing-test>\nExit when: the repro test exits 0\n\nStep 1: Reproduce the bug. If it fails, append a reflection to .loops/reflexion.md before trying a new fix.\n\nSelf-pace this loop.',
     '启动 "反思调试循环" 循环。\n\n目标：失败的测试或重现通过\n最大迭代：8\n迭代间命令：npm test -- --testNamePattern=<failing-test>\n退出条件：重现测试退出码为 0\n\n步骤 1：重现 bug。如果失败，在尝试新修复前将反思追加到 .loops/reflexion.md。\n\n自行节奏此循环。'),

    # 16. PR Watch Loop
    ("pr-watch-loop", "PR Watch Loop", "PR 监视循环",
     "CI", "interval", "间隔触发(15m)", True, 1639, 1444,
     "Poll open PRs labeled codex-watch every 15 minutes, review activity, and flag regressions or stale threads.",
     "每 15 分钟轮询标记为 codex-watch 的开放 PR，审查活动，标记回归或过时线程。",
     "keep codex-watch PRs healthy and unblocked",
     "保持 codex-watch PR 健康无阻塞", None, "gh pr list --label codex-watch --json number,title,state,statusCheckRollup",
     "status report is delivered for every watched PR", "每个被监视的 PR 都交付了状态报告",
     ["Codex", "Cursor"], ["Codex", "Cursor"], "ci, pr, watch, codex",
     [("List watched PRs","List open PRs with the codex-watch label.","gh pr list --label codex-watch --json number,title,state,statusCheckRollup"),("Check CI and reviews","For each watched PR, check failing checks, unresolved review comments.",""),("Report or act","Post a brief status update. Fix trivial CI failures or ping the author.","")],
     [("列出监视的 PR","列出带有 codex-watch 标签的开放 PR。","gh pr list --label codex-watch --json number,title,state,statusCheckRollup"),("检查 CI 和审查","对每个监视的 PR，检查失败检查、未解决的审查评论。",""),("报告或行动","发布简短状态更新。修复琐碎的 CI 失败或通知作者。","")],
     '/loop 15m Start the "PR Watch Loop".\n\nGoal: keep codex-watch PRs healthy and unblocked.\nBetween iterations run: gh pr list --label codex-watch --json number,title,state,statusCheckRollup\nExit when: status report is delivered for every watched PR.\n\nStep 1: List codex-watch PRs, check CI and reviews, and report or fix trivial blockers.',
     '/loop 15m 启动 "PR 监视循环" 循环。\n\n目标：保持 codex-watch PR 健康无阻塞\n迭代间命令：gh pr list --label codex-watch --json number,title,state,statusCheckRollup\n退出条件：每个被监视的 PR 都交付了状态报告\n\n步骤 1：列出 codex-watch PR，检查 CI 和审查，报告或修复琐碎阻塞问题。'),

    # 17. Dependency Upgrade One-by-One
    ("dependency-upgrade-one-by-one", "Dependency Upgrade One-by-One", "逐个依赖升级",
     "Maintenance", "manual", "手动", True, 1182, 1592,
     "Upgrade a single outdated package per iteration, fix breakages, and commit — safer than bulk npm update.",
     "每次迭代升级一个过时的包，修复损坏，提交——比批量 npm update 更安全。",
     "critical outdated deps are upgraded with green tests",
     "关键过时依赖已升级且测试通过", 15, "npm outdated && npm test && npm run build",
     "npm outdated shows no critical packages left or user stops", "npm outdated 显示没有关键包剩余或用户停止",
     ["Cursor", "Claude Code"], ["Cursor"], "dependencies, maintenance, upgrades",
     [("Pick one package","Run npm outdated. Pick the highest-impact outdated package.","npm outdated"),("Upgrade and fix","Upgrade that single package. Fix type errors, API changes.","npm test && npm run build"),("Commit bump","Commit with message like chore(deps): bump <package> to <version>.","")],
     [("选择一个包","运行 npm outdated。选择影响最大的过时包。","npm outdated"),("升级并修复","升级该单个包。修复类型错误、API 变更。","npm test && npm run build"),("提交版本提升","提交信息如 chore(deps): bump <package> to <version>。","")],
     'Start the "Dependency Upgrade One-by-One" loop.\n\nGoal: critical outdated deps are upgraded with green tests\nMax iterations: 15\nBetween iterations run: npm outdated && npm test && npm run build\nExit when: npm outdated shows no critical packages left or user stops\n\nStep 1: Pick one outdated package, upgrade it, fix breakages, commit, and stop. One package per iteration.\n\nSelf-pace this loop.',
     '启动 "逐个依赖升级" 循环。\n\n目标：关键过时依赖已升级且测试绿色\n最大迭代：15\n迭代间命令：npm outdated && npm test && npm run build\n退出条件：npm outdated 显示无关键包剩余或用户停止\n\n步骤 1：选择一个过时包，升级它，修复损坏，提交并停止。每次迭代一个包。\n\n自行节奏此循环。'),

    # 18. Ralph Story Executor
    ("ralph-story-executor", "Ralph Story Executor", "Ralph 故事执行器",
     "Automation", "manual", "手动", True, 1335, 1581,
     "Fresh-context loop: pick one incomplete story from prd.json, implement it, run backpressure checks, commit, and update progress before the next iteration.",
     "新上下文循环：从 prd.json 中选择一个未完成的故事，实现它，运行反向压力检查，提交，在下一次迭代前更新进度。",
     "every story in .ralph/prd.json has passes: true",
     ".ralph/prd.json 中的每个故事都有 passes: true", 20, "npm test && npm run lint && npm run build",
     "no stories remain with passes: false", "没有故事 remaining 有 passes: false",
     ["Cursor", "Claude Code", "Codex"], ["Cursor", "Claude Code"], "ralph, automation, prd, fresh-context",
     [("Read state","Read .ralph/prd.json and .ralph/progress.md.",""),("Implement one story","Implement exactly one user story with minimal scope.",""),("Run backpressure","Run test, lint, and build commands. Fix failures before committing.","npm test && npm run lint && npm run build"),("Commit and record","Commit with a story-scoped message. Set passes: true in prd.json.","")],
     [("读取状态","读取 .ralph/prd.json 和 .ralph/progress.md。",""),("实现一个故事","以最小范围精确实现一个用户故事。",""),("运行反向压力","运行测试、lint 和构建命令。提交前修复失败。","npm test && npm run lint && npm run build"),("提交并记录","用故事范围的消息提交。在 prd.json 中设置 passes: true。","")],
     'Start the "Ralph Story Executor" loop.\n\nGoal: every story in .ralph/prd.json has passes: true\nMax iterations: 20\nBetween iterations run: npm test && npm run lint && npm run build\nExit when: no stories remain with passes: false (respond "ALL STORIES ARE COMPLETE")\n\nStep 1: Read .ralph/prd.json and .ralph/progress.md. Pick one incomplete story, implement it, run backpressure checks, commit, update prd.json and progress.md, then stop this iteration.\n\nSelf-pace this loop. Each iteration does exactly one story. State lives on disk, not in chat history.',
     '启动 "Ralph 故事执行器" 循环。\n\n目标：.ralph/prd.json 中的每个故事都有 passes: true\n最大迭代：20\n迭代间命令：npm test && npm run lint && npm run build\n退出条件：没有故事 remaining 有 passes: false（回复 "ALL STORIES ARE COMPLETE"）\n\n步骤 1：读取 .ralph/prd.json 和 .ralph/progress.md。选择一个未完成故事，实现它，运行反向压力检查，提交，更新 prd.json 和 progress.md，然后停止本次迭代。\n\n自行节奏此循环。每次迭代正好一个故事。状态保存在磁盘上，而非聊天历史中。'),

    # 19. Investigation Script Loop
    ("investigation-script-loop", "Investigation Script Loop", "调查脚本循环",
     "Debugging", "manual", "手动", True, 1518, 1029,
     "Write a small throwaway script to reproduce a bug, run it, read output, and iterate until the root cause is proven.",
     "编写一个小型一次性脚本来重现 bug，运行它，读取输出，迭代直到根本原因被证明。",
     "prove the root cause with a minimal repro script",
     "用最小重现脚本证明根本原因", 8, "node scripts/investigate.mjs",
     "script output demonstrates root cause", "脚本输出演示根本原因",
     ["Cursor", "Claude Code", "Codex"], ["Cursor", "Claude Code"], "debugging, repro, scripts",
     [("Write probe script","Create a ~20-line script that reproduces the bug.",""),("Run and read","Execute the script and capture stdout/stderr.",""),("Adjust hypothesis","Update the script or notes based on output.","")],
     [("编写探查脚本","创建一个约 20 行的脚本来重现 bug。",""),("运行并读取","执行脚本并捕获 stdout/stderr。",""),("调整假设","基于输出更新脚本或笔记。","")],
     'Start the "Investigation Script Loop" loop.\n\nGoal: prove the root cause with a minimal repro script\nMax iterations: 8\nBetween iterations run: node scripts/investigate.mjs\nExit when: script output demonstrates root cause\n\nStep 1: Write a tiny throwaway script that reproduces the issue. Run it and iterate on what the output shows.\n\nSelf-pace this loop.',
     '启动 "调查脚本循环" 循环。\n\n目标：用最小重现脚本证明根本原因\n最大迭代：8\n迭代间命令：node scripts/investigate.mjs\n退出条件：脚本输出演示根本原因\n\n步骤 1：编写一个小型一次性脚本来重现问题。运行它并根据输出内容进行迭代。\n\n自行节奏此循环。'),

    # 20. Changelog Sync After Ship
    ("changelog-sync-after-ship", "Changelog Sync After Ship", "发布后更新日志同步",
     "Docs", "manual", "手动", True, 1369, 1597,
     "After shipping a feature, loop until CHANGELOG.md has a user-facing entry and conventional commits are reflected.",
     "发布功能后，循环直到 CHANGELOG.md 有面向用户的条目并反映约定式提交。",
     "CHANGELOG.md has accurate [Unreleased] entries for this ship",
     "CHANGELOG.md 有此版本准确的 [Unreleased] 条目", 3, "git log -5 --oneline",
     "changelog covers all user-visible changes", "更新日志涵盖所有用户可见的变更",
     ["Claude Code", "Cursor"], ["Claude Code"], "docs, changelog, release",
     [("Diff since last tag","List commits since the last release tag.","git log $(git describe --tags --abbrev=0 2>/dev/null || echo HEAD~20)..HEAD --oneline"),("Write changelog entry","Add a Keep-a-Changelog entry under [Unreleased].",""),("Verify format","Confirm CHANGELOG follows project format.","")],
     [("自上次标签以来的差异","列出自上次发布标签以来的提交。","git log $(git describe --tags --abbrev=0 2>/dev/null || echo HEAD~20)..HEAD --oneline"),("编写更新日志条目","在 [Unreleased] 下添加 Keep-a-Changelog 条目。",""),("验证格式","确认 CHANGELOG 符合项目格式。","")],
     'Start the "Changelog Sync After Ship" loop.\n\nGoal: CHANGELOG.md has accurate [Unreleased] entries for this ship\nMax iterations: 3\nBetween iterations run: git log -5 --oneline\nExit when: changelog covers all user-visible changes\n\nStep 1: Review recent commits, write Keep-a-Changelog entries for user-visible changes, and verify completeness.\n\nSelf-pace this loop.',
     '启动 "发布后更新日志同步" 循环。\n\n目标：CHANGELOG.md 有此次发布的准确 [Unreleased] 条目\n最大迭代：3\n迭代间命令：git log -5 --oneline\n退出条件：更新日志涵盖所有用户可见的变更\n\n步骤 1：审查最近的提交，为用户可见变更编写 Keep-a-Changelog 条目，验证完整性。\n\n自行节奏此循环。'),
]:
    add(slug, title, title_cn, category, trigger, trigger_cn, official, views, installs,
        desc, desc_cn, goal, goal_cn, max_iter, check_cmd, exit_cond, exit_cond_cn,
        agents, best_for, tags, steps_en, steps_cn, kickoff, kickoff_cn)

# 22. OpenAPI Sync Until Valid
add("openapi-sync-until-valid", "OpenAPI Sync Until Valid", "OpenAPI 同步直到有效",
    "API", "manual", "手动", True, 1642, 1914,
    "Keep openapi.yaml valid and in sync with route handlers — lint the spec and fix drift each pass.",
    "保持 openapi.yaml 有效并与路由处理器同步——每次检查 lint 规范并修复漂移。",
    "openapi.yaml lints clean and matches implemented routes",
    "openapi.yaml lint 干净且匹配实现的路由", 8, "npx @redocly/cli lint openapi.yaml",
    "OpenAPI lint exits 0", "OpenAPI lint 退出码为 0",
    ["Cursor"], ["Cursor"], "api, openapi, docs",
    [("Lint OpenAPI","Validate openapi.yaml with spectral or swagger-cli.","npx @redocly/cli lint openapi.yaml"),("Sync handlers","Update route handlers or the spec so documented paths and schemas match reality.","")],
    [("Lint OpenAPI","用 spectral 或 swagger-cli 验证 openapi.yaml。","npx @redocly/cli lint openapi.yaml"),("同步处理器","更新路由处理器或规范，使文档路径和模式匹配实际。","")],
    'Start the "OpenAPI Sync Until Valid" loop.\n\nGoal: openapi.yaml lints clean and matches implemented routes\nMax iterations: 8\nBetween iterations run: npx @redocly/cli lint openapi.yaml\nExit when: OpenAPI lint exits 0\n\nStep 1: Lint openapi.yaml. Fix spec errors and handler drift until lint passes.\n\nSelf-pace this loop.',
    '启动 "OpenAPI 同步直到有效" 循环。\n\n目标：openapi.yaml lint 干净且匹配实现的路由\n最大迭代：8\n迭代间命令：npx @redocly/cli lint openapi.yaml\n退出条件：OpenAPI lint 退出码为 0\n\n步骤 1：Lint openapi.yaml。修复规范错误和处理器漂移直到 lint 通过。\n\n自行节奏此循环。',
)

# 23. Staging Smoke Test
add("staging-smoke-test", "Staging Smoke Test", "预发布冒烟测试",
    "DevOps", "manual", "手动", True, 1405, 1679,
    "Run a fixed smoke checklist against staging after deploy: auth, core flows, and error budgets.",
    "部署后对预发布环境运行固定冒烟检查清单：认证、核心流程和错误预算。",
    "staging smoke checklist passes",
    "预发布冒烟检查清单通过", 6, "npm run smoke:staging",
    "smoke command exits 0", "冒烟命令退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor"], "staging, smoke-test, deploy",
    [("Run smoke checklist","Execute the staging smoke script or manual checklist.","npm run smoke:staging"),("Fix failures","If smoke fails, trace logs, fix the smallest issue.",""),("Confirm green","Re-run smoke until all checklist items pass.","npm run smoke:staging")],
    [("运行冒烟检查清单","执行预发布冒烟脚本或手动检查清单。","npm run smoke:staging"),("修复失败","如果冒烟失败，跟踪日志，修复最小问题。",""),("确认为绿色","重新运行冒烟直到所有检查项通过。","npm run smoke:staging")],
    'Start the "Staging Smoke Test" loop.\n\nGoal: staging smoke checklist passes\nMax iterations: 6\nBetween iterations run: npm run smoke:staging\nExit when: smoke command exits 0\n\nStep 1: Run the staging smoke checklist. Fix the first failing item, then repeat.\n\nSelf-pace this loop.',
    '启动 "预发布冒烟测试" 循环。\n\n目标：预发布冒烟检查清单通过\n最大迭代：6\n迭代间命令：npm run smoke:staging\n退出条件：冒烟命令退出码为 0\n\n步骤 1：运行预发布冒烟检查清单。修复第一个失败项，然后重复。\n\n自行节奏此循环。',
)

# 24. De-Sloppify Pass
add("de-sloppify-pass", "De-Sloppify Pass", "去 AI 污染检查",
    "Review", "manual", "手动", True, 1981, 1825,
    "After implementation, run a cleanup pass: remove debug code, tighten naming, delete dead branches, and align with project conventions.",
    "实现后，运行清理检查：移除调试代码、收紧命名、删除死分支、与项目规范对齐。",
    "recent changes are clean, minimal, and convention-aligned",
    "最近的变更是干净、最小且符合规范的", 4, "npm run lint && npm test",
    "review finds no slop and checks pass", "审查发现 no slop 且检查通过",
    ["Claude Code", "Cursor"], ["Claude Code", "Cursor"], "review, quality, cleanup",
    [("Scan for slop","Review recent changes for debug logs, commented code, TODO hacks.",""),("Clean up","Apply minimal fixes: delete dead code, extract helpers.",""),("Verify","Run lint and tests to ensure cleanup did not break behavior.","npm run lint && npm test")],
    [("扫描 AI 污染","审查最近的变更是否存在调试日志、注释代码、TODO hack。",""),("清理","应用最小修复：删除死代码、提取辅助函数。",""),("验证","运行 lint 和测试确保清理未破坏行为。","npm run lint && npm test")],
    'Start the "De-Sloppify Pass" loop.\n\nGoal: recent changes are clean, minimal, and convention-aligned\nMax iterations: 4\nBetween iterations run: npm run lint && npm test\nExit when: review finds no slop and checks pass\n\nStep 1: Review the diff for debug code, dead branches, and naming issues. Fix them with minimal diffs.\n\nSelf-pace this loop.',
    '启动 "去 AI 污染检查" 循环。\n\n目标：最近的变更是干净、最小且符合规范的\n最大迭代：4\n迭代间命令：npm run lint && npm test\n退出条件：审查未发现 AI 污染且检查通过\n\n步骤 1：审查 diff 中的调试代码、死分支和命名问题。用最小 diff 修复它们。\n\n自行节奏此循环。',
)

# 25. PR Babysitter
add("pr-babysitter", "PR Babysitter", "PR 保姆",
    "CI", "interval", "间隔触发(15m)", True, 1185, 1778,
    "Every 15 minutes, inspect open PRs with a watch label: nudge reviewers, fix CI, rebase if behind main.",
    "每 15 分钟检查带有监视标签的开放 PR：提醒审查者、修复 CI、落后 main 则 rebase。",
    "open PRs labeled codex-watch are healthy (CI green, rebased, not stale)",
    "标记为 codex-watch 的开放 PR 健康（CI 绿色、已 rebase、不陈旧）",
    20, 'gh pr list --label "codex-watch"',
    "each watched PR is green and current, or escalated", "每个被监视的 PR 是绿色且最新的，或已升级",
    ["Codex", "Cursor"], ["Codex", "Cursor"], "pr, github, ci, boris-cherny",
    [("List watched PRs","List open PRs with the watch label.","gh pr list --label \"codex-watch\" --json number,title,mergeable,statusCheckRollup"),("Triage each PR","For each PR: if CI failed, fix once; if behind main, rebase.",""),("Escalate blockers","Stop on merge conflicts needing product decisions.","")],
    [("列出监视的 PR","列出带有监视标签的开放 PR。","gh pr list --label \"codex-watch\" --json number,title,mergeable,statusCheckRollup"),("分类每个 PR","对每个 PR：如果 CI 失败，修复一次；如果落后 main，rebase。",""),("上报阻塞问题","在需要产品决策的合并冲突时停止。","")],
    '/loop 15m Start the "PR Babysitter" loop.\n\nGoal: open PRs labeled codex-watch are healthy (CI green, rebased, not stale).\nMax iterations: 20.\nBetween iterations run: gh pr list --label "codex-watch"\nExit when: each watched PR is green and current, or escalated.\n\nStep 1: List watched PRs. Fix CI once, rebase if behind, comment if stale. Escalate repeated failures.',
    '/loop 15m 启动 "PR 保姆" 循环。\n\n目标：标记为 codex-watch 的开放 PR 健康（CI 绿色、已 rebase、不陈旧）\n最大迭代：20\n迭代间命令：gh pr list --label "codex-watch"\n退出条件：每个被监视的 PR 是绿色且最新的，或已升级\n\n步骤 1：列出监视的 PR。修复 CI 一次，落后则 rebase，陈旧则评论。升级重复失败。',
)

# 26. API Contract Until Match
add("api-contract-until-match", "API Contract Until Match", "API 契约直到匹配",
    "API", "manual", "手动", True, 1732, 1551,
    "Loop until API responses match the OpenAPI or JSON Schema contract — catch drift between docs and implementation.",
    "循环直到 API 响应匹配 OpenAPI 或 JSON Schema 契约——捕获文档和实现之间的漂移。",
    "API implementation matches the published contract",
    "API 实现匹配已发布的契约", 10, "npm run test:contract",
    "contract test suite exits 0", "契约测试套件退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor"], "api, openapi, contract-testing",
    [("Run contract tests","Run contract tests against openapi.yaml or schema fixtures.","npm run test:contract"),("Fix implementation or spec","Fix the smallest change: update handler types or correct the spec.","")],
    [("运行契约测试","针对 openapi.yaml 或 schema 夹具运行契约测试。","npm run test:contract"),("修复实现或规范","做最小的变更：更新处理器类型或修正规范。","")],
    'Start the "API Contract Until Match" loop.\n\nGoal: API implementation matches the published contract\nMax iterations: 10\nBetween iterations run: npm run test:contract\nExit when: contract test suite exits 0\n\nStep 1: Run contract tests. Fix each schema/response mismatch with minimal diffs, then re-run.\n\nSelf-pace this loop.',
    '启动 "API 契约直到匹配" 循环。\n\n目标：API 实现匹配已发布的契约\n最大迭代：10\n迭代间命令：npm run test:contract\n退出条件：契约测试套件退出码为 0\n\n步骤 1：运行契约测试。用最小 diff 修复每个模式/响应不匹配，然后重新运行。\n\n自行节奏此循环。',
)

# 21. Autoloop TDD
add("autoloop-tdd", "Autoloop TDD", "自动循环 TDD",
    "Testing", "manual", "手动", True, 1576, 1554,
    "Test-first loop: write a failing test, implement the minimum code to pass, refactor, and repeat.",
    "测试优先循环：编写失败测试，实现最小通过代码，重构，重复。",
    "implement the target behavior test-first with a green suite",
    "测试优先实现目标行为且套件为绿色", 12, "npm test",
    "target behavior is covered and all tests pass", "目标行为已覆盖且所有测试通过",
    ["Claude Code", "Cursor"], ["Claude Code"], "tdd, testing, red-green-refactor",
    [("Write failing test","Write a focused test for the next behavior.","npm test -- --testPathPattern=<new-test>"),("Implement minimum code","Write the smallest implementation that makes the new test pass.",""),("Verify green","Run the new test and full suite to confirm.","npm test"),("Refactor","Clean up duplication and naming while keeping tests green.","npm test")],
    [("编写失败测试","编写下一个行为的针对性测试。","npm test -- --testPathPattern=<new-test>"),("实现最小代码","编写使新测试通过的最小实现。",""),("验证绿色","运行新测试和完整套件确认。","npm test"),("重构","清理重复和命名同时保持测试绿色。","npm test")],
    'Start the "Autoloop TDD" loop.\n\nGoal: implement the target behavior test-first with a green suite\nMax iterations: 12\nBetween iterations run: npm test\nExit when: target behavior is covered and all tests pass\n\nStep 1: Write a failing test for the next behavior, implement the minimum code to pass, refactor, and repeat.\n\nSelf-pace this loop.',
    '启动 "自动循环 TDD" 循环。\n\n目标：测试优先实现目标行为且套件为绿色\n最大迭代：12\n迭代间命令：npm test\n退出条件：目标行为已覆盖且所有测试通过\n\n步骤 1：为下一个行为编写失败测试，实现最小通过代码，重构，重复。\n\n自行节奏此循环。',
    ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
    ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"],
)

# 27. Lint and Typecheck Fix
add("lint-typecheck-fix", "Lint and Typecheck Fix", "Lint 和类型检查修复",
    "Testing", "manual", "手动", True, 1727, 1897,
    "Run lint and typecheck, fix reported issues, and loop until the codebase is clean.", "运行 lint 和类型检查，修复报告的问题，循环直到代码库干净。",
    "lint and typecheck are clean", "lint 和类型检查干净", 8, "npm run lint && npx tsc --noEmit",
    "both commands exit 0", "两个命令都退出码为 0",
    ["Cursor"], ["Cursor"], "lint, typescript, quality",
    [("Run lint and typecheck","Run lint and TypeScript checks.","npm run lint && npx tsc --noEmit"),("Fix issues","Fix lint and type errors with minimal changes.","")],
    [("运行 lint 和类型检查","运行 lint 和 TypeScript 检查。","npm run lint && npx tsc --noEmit"),("修复问题","用最小变更修复 lint 和类型错误。","")],
    'Start the "Lint and Typecheck Fix" loop.\n\nGoal: lint and typecheck are clean\nMax iterations: 8\nBetween iterations run: npm run lint && npx tsc --noEmit\nExit when: both commands exit 0\n\nStep 1: Run lint and typecheck. Fix reported issues with minimal diffs, then repeat.\n\nSelf-pace this loop.',
    '启动 "Lint 和类型检查修复" 循环。\n\n目标：lint 和类型检查干净\n最大迭代：8\n迭代间命令：npm run lint && npx tsc --noEmit\n退出条件：两个命令都退出码为 0\n\n步骤 1：运行 lint 和类型检查。用最小 diff 修复报告的问题，然后重复。\n\n自行节奏此循环。',
     ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics"],
     ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题"])

# 28. Fix CI Until Green
add("fix-ci-until-green", "Fix CI Until Green", "修复 CI 直到变绿",
    "CI", "manual", "手动", True, 2048, 1423,
    "Fetch the latest failed CI run, reproduce the failure locally, fix it, and repeat until checks pass.", "获取最新失败的 CI 运行，本地重现失败，修复它，重复直到检查通过。",
    "latest CI run on this branch passes", "此分支的最新 CI 运行通过", 8,
    "gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'",
    "latest run conclusion is success", "最新运行结论为成功",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"], "ci, github, fix",
    [("Fetch failed run","Find the latest failed CI run on this branch.","gh run list --branch $(git branch --show-current) --status failure --limit 1"),("Reproduce locally","Run the failing CI step locally.",""),("Apply fix","Fix the root cause with a minimal diff.",""),("Push and verify","Push the fix and wait for CI.","gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'")],
    [("获取失败运行","找到此分支上最新的失败 CI 运行。","gh run list --branch $(git branch --show-current) --status failure --limit 1"),("本地重现","本地运行失败的 CI 步骤。",""),("应用修复","用最小 diff 修复根本原因。",""),("推送并验证","推送修复并等待 CI。","gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'")],
    "Start the \"Fix CI Until Green\" loop.\n\nGoal: latest CI run on this branch passes\nMax iterations: 8\nBetween iterations run: gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'\nExit when: latest run conclusion is success\n\nStep 1: Find the latest failed CI run, read logs, reproduce locally, fix root cause, push, and verify.\n\nSelf-pace this loop.",
    "启动 \"修复 CI 直到变绿\" 循环。\n\n目标：此分支的最新 CI 运行通过\n最大迭代：8\n迭代间命令：gh run list --branch $(git branch --show-current) --limit 1 --json conclusion -q '.[0].conclusion'\n退出条件：最新运行结论为成功\n\n步骤 1：找到最新失败的 CI 运行，读取日志，本地重现，修复根本原因，推送并验证。\n\n自行节奏此循环。")

# 29. Migration Until Applied
add("migration-until-applied", "Migration Until Applied", "迁移直到应用",
    "Database", "manual", "手动", True, 1642, 1647,
    "Run database migrations, fix schema issues, and loop until migrations apply cleanly in dev.", "运行数据库迁移，修复模式问题，循环直到迁移在开发环境中干净地应用。",
    "all database migrations apply cleanly", "所有数据库迁移干净地应用", 6,
    "npx prisma migrate status", "migrate status shows no pending failures",
    "迁移状态显示没有待处理的失败",
    ["Cursor", "Claude Code"], ["Cursor"], "database, prisma, migrations",
    [("Run migrations","Apply pending migrations with the project's migration command.","npx prisma migrate dev"),("Fix schema errors","If migration fails, fix schema or SQL.",""),("Verify","Confirm migration history is consistent.","npx prisma migrate status")],
    [("运行迁移","使用项目的迁移命令应用待处理的迁移。","npx prisma migrate dev"),("修复模式错误","如果迁移失败，修复模式或 SQL。",""),("验证","确认迁移历史一致。","npx prisma migrate status")],
    'Start the "Migration Until Applied" loop.\n\nGoal: all database migrations apply cleanly\nMax iterations: 6\nBetween iterations run: npx prisma migrate status\nExit when: migrate status shows no pending failures\n\nStep 1: Run migrations. Fix schema or SQL errors, then repeat until status is clean.\n\nSelf-pace this loop.',
    '启动 "迁移直到应用" 循环。\n\n目标：所有数据库迁移干净地应用\n最大迭代：6\n迭代间命令：npx prisma migrate status\n退出条件：迁移状态显示没有待处理的失败\n\n步骤 1：运行迁移。修复模式或 SQL 错误，然后重复直到状态干净。\n\n自行节奏此循环。')

# 30. Format Until Clean
add("format-until-clean", "Format Until Clean", "格式化直到干净",
    "Testing", "manual", "手动", True, 1699, 1706,
    "Run the formatter, fix any remaining style issues, and loop until the codebase formats cleanly with no diffs.", "运行格式化程序，修复任何剩余的样式问题，循环直到代码库格式化后没有 diff。",
    "formatter runs cleanly with no remaining diff", "格式化程序运行干净，没有剩余 diff", 5,
    "npm run format", "format command succeeds and git diff is empty",
    "格式化命令成功且 git diff 为空",
    ["Cursor"], ["Cursor"], "format, prettier, quality",
    [("Run formatter","Run the project formatter (prettier, biome, etc.).","npm run format"),("Check diff","If formatting changed files, review diff for unintended edits.",""),("Confirm clean","Re-run formatter and confirm working tree is stable.","npm run format && git diff --quiet")],
    [("运行格式化程序","运行项目格式化程序（prettier、biome 等）。","npm run format"),("检查 diff","如果格式化更改了文件，审查 diff 是否有意外编辑。",""),("确认干净","重新运行格式化程序并确认工作树稳定。","npm run format && git diff --quiet")],
    'Start the "Format Until Clean" loop.\n\nGoal: formatter runs cleanly with no remaining diff\nMax iterations: 5\nBetween iterations run: npm run format\nExit when: format command succeeds and git diff is empty\n\nStep 1: Run the formatter. Fix any issues it cannot auto-fix, then repeat.\n\nSelf-pace this loop.',
    '启动 "格式化直到干净" 循环。\n\n目标：格式化程序运行干净，没有剩余 diff\n最大迭代：5\n迭代间命令：npm run format\n退出条件：格式化命令成功且 git diff 为空\n\n步骤 1：运行格式化程序。修复它无法自动修复的问题，然后重复。\n\n自行节奏此循环。',
     ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
     ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"]),

# 31. Security Audit Weekly
add("security-audit-weekly", "Security Audit Weekly", "每周安全审计",
    "Maintenance", "interval", "间隔触发(7d)", True, 1080, 1818,
    "Weekly npm audit scan, triage vulnerabilities by severity, and propose or apply safe patches.", "每周 npm 审计扫描，按严重程度分类漏洞，提议或应用安全补丁。",
    "deliver a weekly npm audit summary with a remediation plan", "交付每周 npm 审计摘要和修复计划", None,
    "npm audit --json", "summary is posted with prioritized fixes",
    "摘要已发布并附有优先修复", ["Claude Code", "Cursor"], ["Claude Code"], "security, npm, audit, maintenance",
    [("Run npm audit","Run npm audit and capture findings.","npm audit --json"),("Triage findings","Group vulnerabilities by severity and exploitability.",""),("Propose fixes","Recommend npm audit fix, targeted overrides, or dependency bumps.","")],
    [("运行 npm audit","运行 npm audit 并捕获发现。","npm audit --json"),("分类发现","按严重程度和可利用性对漏洞分组。",""),("建议修复","推荐 npm audit fix、针对性覆盖或依赖版本提升。","")],
    '/loop 7d Start the "Security Audit Weekly" loop.\n\nGoal: deliver a weekly npm audit summary with a remediation plan.\nBetween iterations run: npm audit --json\nExit when: summary is posted with prioritized fixes.\n\nStep 1: Run npm audit, triage by severity, and propose safe remediation steps.',
    '/loop 7d 启动 "每周安全审计" 循环。\n\n目标：交付每周 npm 审计摘要和修复计划\n迭代间命令：npm audit --json\n退出条件：摘要已发布并附有优先修复\n\n步骤 1：运行 npm audit，按严重程度分类，建议安全的修复步骤。')

# 32. Build Until Green
add("build-until-green", "Build Until Green", "构建直到变绿",
    "Testing", "manual", "手动", True, 1892, 1922,
    "Run the production build, fix compile and bundling errors, and loop until the build succeeds.", "运行生产构建，修复编译和打包错误，循环直到构建成功。",
    "production build succeeds", "生产构建成功", 10, "npm run build",
    "npm run build exits 0", "npm run build 退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"], "build, compile, ci",
    [("Run build","Run the project build command and capture all errors.","npm run build"),("Fix build errors","Fix compile, type, and bundling errors one at a time.",""),("Re-run build","Run the build again and confirm errors are resolved.","npm run build")],
    [("运行构建","运行项目构建命令并捕获所有错误。","npm run build"),("修复构建错误","一次修复一个编译、类型和打包错误。",""),("重新运行构建","再次运行构建并确认错误已解决。","npm run build")],
    'Start the "Build Until Green" loop.\n\nGoal: production build succeeds\nMax iterations: 10\nBetween iterations run: npm run build\nExit when: npm run build exits 0\n\nStep 1: Run the build. If it fails, fix the first error, then repeat until green.\n\nSelf-pace this loop.',
    '启动 "构建直到变绿" 循环。\n\n目标：生产构建成功\n最大迭代：10\n迭代间命令：npm run build\n退出条件：npm run build 退出码为 0\n\n步骤 1：运行构建。如果失败，修复第一个错误，然后重复直到变绿。\n\n自行节奏此循环。',
    ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
    ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"])

# 33. E2E Until Green
add("e2e-until-green", "E2E Until Green", "E2E 直到变绿",
    "Testing", "manual", "手动", True, 1536, 1065,
    "Run end-to-end tests, fix UI and integration failures, and loop until the E2E suite passes.", "运行端到端测试，修复 UI 和集成失败，循环直到 E2E 套件通过。",
    "E2E suite passes", "E2E 套件通过", 10, "npm run test:e2e",
    "E2E command exits 0", "E2E 命令退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor"], "e2e, playwright, testing",
     [("Run E2E","Run the project\'s E2E test command and capture failures.","npm run test:e2e"),("Fix failures","Fix the smallest root cause for failing E2E specs.",""),("Re-run E2E","Re-run E2E until all specs pass.","npm run test:e2e")],
     [("运行 E2E","运行项目的 E2E 测试命令并捕获失败。","npm run test:e2e"),("修复失败","修复失败的 E2E 规范的最小的根本原因。",""),("重新运行 E2E","重新运行 E2E 直到所有规范通过。","npm run test:e2e")],
     'Start the "E2E Until Green" loop.\n\nGoal: E2E suite passes\nMax iterations: 10\nBetween iterations run: npm run test:e2e\nExit when: E2E command exits 0\n\nStep 1: Run E2E tests. Fix the first failing spec, then repeat.\n\nSelf-pace this loop.',
     '启动 "E2E 直到变绿" 循环。\n\n目标：E2E 套件通过\n最大迭代：10\n迭代间命令：npm run test:e2e\n退出条件：E2E 命令退出码为 0\n\n步骤 1：运行 E2E 测试。修复第一个失败的规范，然后重复。\n\n自行节奏此循环。',
     ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
    ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"])

# 34. Spec-First Ship
add("spec-first-ship", "Spec-First Ship", "规范优先发布",
    "Planning", "manual", "手动", True, 2028, 1234,
    "Implement from a written spec.md checklist — each iteration completes one unchecked requirement with verification.", "从书面的 spec.md 检查清单实现——每次迭代完成一个未勾选的需求并验证。",
    "every requirement in spec.md is implemented and checked off", "spec.md 中的每个需求都已实现并勾选", 15,
    "npm test", "spec.md has no unchecked requirements",
    "spec.md 没有未勾选的需求",
    ["Claude Code", "Cursor", "Codex"], ["Claude Code", "Cursor"], "planning, spec, requirements",
    [("Read spec","Read spec.md. Pick the first unchecked requirement.",""),("Implement requirement","Implement that single requirement with tests.",""),("Verify","Run tests and manual checks listed in the spec.","npm test")],
    [("读取规范","读取 spec.md。选择第一个未检查的需求。",""),("实现需求","用测试实现该单个需求。",""),("验证","运行规范中列出的测试和手动检查。","npm test")],
    'Start the "Spec-First Ship" loop.\n\nGoal: every requirement in spec.md is implemented and checked off\nMax iterations: 15\nBetween iterations run: npm test\nExit when: spec.md has no unchecked requirements\n\nStep 1: Read spec.md, implement the first unchecked item, verify it, mark [x], and stop this iteration.\n\nSelf-pace this loop.',
    '启动 "规范优先发布" 循环。\n\n目标：spec.md 中的每个需求都已实现并勾选\n最大迭代：15\n迭代间命令：npm test\n退出条件：spec.md 没有未勾选的需求\n\n步骤 1：读取 spec.md，实现第一个未检查项，验证，标记 [x]，停止本次迭代。\n\n自行节奏此循环。')

# 35. Merge Conflict Resolver
add("merge-conflict-resolver", "Merge Conflict Resolver", "合并冲突解决器",
    "Git", "manual", "手动", True, 1552, 1584,
    "Rebase or merge target branch, resolve conflicts file by file, and loop until the branch is current and tests pass.", "Rebase 或 merge 目标分支，逐个文件解决冲突，循环直到分支为最新且测试通过。",
    "branch is rebased on main with no conflicts and tests pass", "分支已 rebase 到 main，无冲突且测试通过", 8,
    "npm test", "rebase completes and tests exit 0",
    "rebase 完成且测试退出码为 0",
    ["Cursor", "Claude Code"], ["Cursor", "Claude Code"], "git, rebase, merge",
    [("Update branch","Fetch latest main and attempt rebase or merge.","git fetch origin && git rebase origin/main"),("Resolve conflicts","For each conflict, read both sides, preserve intent, and resolve.",""),("Verify","Run tests after each resolution batch.","npm test")],
    [("更新分支","获取最新的 main 并尝试 rebase 或 merge。","git fetch origin && git rebase origin/main"),("解决冲突","对每个冲突，阅读双方代码，保留意图并解决。",""),("验证","每批解决后运行测试。","npm test")],
    'Start the "Merge Conflict Resolver" loop.\n\nGoal: branch is rebased on main with no conflicts and tests pass\nMax iterations: 8\nBetween iterations run: npm test\nExit when: rebase completes and tests exit 0\n\nStep 1: Rebase on main. Resolve conflicts one file at a time, run tests, continue.\n\nSelf-pace this loop.',
    '启动 "合并冲突解决器" 循环。\n\n目标：分支已 rebase 到 main，无冲突且测试通过\n最大迭代：8\n迭代间命令：npm test\n退出条件：rebase 完成且测试退出码为 0\n\n步骤 1：Rebase 到 main。一次解决一个文件的冲突，运行测试，继续。\n\n自行节奏此循环。')

# 36. Visual Regression Until Match
add("visual-regression-until-match", "Visual Regression Until Match", "视觉回归直到匹配",
    "Testing", "manual", "手动", True, 1301, 1210,
    "Run Playwright or Percy visual snapshots on UI changes; fix unintended diffs until baselines match intentionally.", "在 UI 变更上运行 Playwright 或 Percy 视觉快照；修复意外 diff 直到基线有意匹配。",
    "visual regression suite passes with intentional UI only", "视觉回归套件通过，仅有意 UI 变更", 6,
    "npx playwright test --grep @visual", "visual tests exit 0",
    "视觉测试退出码为 0",
    ["Cursor"], ["Cursor"], "testing, visual, playwright, ui",
    [("Run visual tests","Run visual regression tests. List screenshots that differ from baseline.","npx playwright test --grep @visual"),("Fix or approve","If diffs are bugs, fix CSS/markup. If intentional, update snapshots.","")],
    [("运行视觉测试","运行视觉回归测试。列出与基线不同的截图。","npx playwright test --grep @visual"),("修复或批准","如果 diff 是 bug，修复 CSS/标记。如果是有意的，更新快照。","")],
    'Start the "Visual Regression Until Match" loop.\n\nGoal: visual regression suite passes with intentional UI only\nMax iterations: 6\nBetween iterations run: npx playwright test --grep @visual\nExit when: visual tests exit 0\n\nStep 1: Run visual tests. Fix unintended UI diffs; update baselines only for deliberate design changes.\n\nSelf-pace this loop.',
    '启动 "视觉回归直到匹配" 循环。\n\n目标：视觉回归套件通过，仅有意 UI 变更\n最大迭代：6\n迭代间命令：npx playwright test --grep @visual\n退出条件：视觉测试退出码为 0\n\n步骤 1：运行视觉测试。修复意外 UI diff；仅对设计变更更新基线。\n\n自行节奏此循环。',
    ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
    ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"])

# 37. Dependency Audit Weekly
add("dependency-audit-weekly", "Dependency Audit Weekly", "每周依赖审计",
    "Maintenance", "interval", "间隔触发(7d)", True, 1707, 1208,
    "Weekly loop to check outdated dependencies, propose safe upgrades, and open a summary.", "每周循环检查过时依赖、建议安全升级并打开摘要。",
    "deliver a weekly dependency audit summary", "交付每周依赖审计摘要", None,
    "npm outdated || true", "summary is posted with recommended upgrades",
    "摘要已发布并附有推荐升级",
    ["Claude Code", "Cursor"], ["Claude Code", "Cursor"], "dependencies, maintenance, security",
    [("List outdated packages","Run npm outdated and summarize major vs patch updates.","npm outdated || true"),("Propose upgrades","Recommend safe upgrades. Flag breaking changes.","")],
    [("列出过时包","运行 npm outdated 并总结主要与补丁更新。","npm outdated || true"),("建议升级","推荐安全升级。标记破坏性变更。","")],
    '/loop 7d Start the "Dependency Audit Weekly" loop.\n\nGoal: deliver a weekly dependency audit summary.\nBetween iterations run: npm outdated || true\nExit when: summary is posted with recommended upgrades.\n\nStep 1: Run npm outdated, categorize updates, and propose a safe upgrade plan.',
    '/loop 7d 启动 "每周依赖审计" 循环。\n\n目标：交付每周依赖审计摘要\n迭代间命令：npm outdated || true\n退出条件：摘要已发布并附有推荐升级\n\n步骤 1：运行 npm outdated，分类更新，建议安全升级计划。')

# 38. Deploy Verification Loop
add("deploy-verification-loop", "Deploy Verification Loop", "部署验证循环",
    "DevOps", "interval", "间隔触发(15m)", True, 1636, 1888,
    "On an interval, hit health and smoke endpoints after a deploy until all checks return healthy responses.", "按间隔在部署后访问健康检查和冒烟端点，直到所有检查返回健康响应。",
    "all post-deploy health and smoke endpoints return success", "所有部署后健康检查和冒烟端点返回成功", 8,
    "curl -fsS <your-health-url>", "every configured endpoint succeeds",
    "每个配置的端点都成功",
    ["Codex", "Cursor", "Claude Code"], ["Codex", "Cursor"], "deploy, devops, smoke-test",
    [("Check health endpoints","Curl configured health/smoke URLs.","curl -fsS https://your-app.example/health"),("Investigate failures","If any endpoint fails, check recent deploy logs.",""),("Re-verify","Re-run health checks after fixes.","")],
    [("检查健康端点","curl 配置的健康/冒烟 URL。","curl -fsS https://your-app.example/health"),("调查失败","如果任何端点失败，检查最近的部署日志。",""),("重新验证","修复后重新运行健康检查。","")],
    '/loop 15m Start the "Deploy Verification Loop".\n\nGoal: all post-deploy health and smoke endpoints return success.\nMax iterations: 8.\nBetween iterations run: curl -fsS <your-health-url>\nExit when: every configured endpoint succeeds.\n\nStep 1: Hit health/smoke URLs. If any fail, inspect deploy logs and fix or escalate.',
    '/loop 15m 启动 "部署验证循环" 循环。\n\n目标：所有部署后健康检查和冒烟端点返回成功\n最大迭代：8\n迭代间命令：curl -fsS <your-health-url>\n退出条件：每个配置的端点都成功\n\n步骤 1：访问健康/冒烟 URL。如果有失败，检查部署日志并修复或上报。')

# 39. Knip Until Clean
add("knip-until-clean", "Knip Until Clean", "Knip 直到干净",
    "Maintenance", "manual", "手动", True, 1507, 1463,
    "Find and remove dead exports, unused files, and orphan dependencies — loop until knip reports clean.", "查找并移除死导出、未使用的文件和孤立依赖——循环直到 knip 报告干净。",
    "knip reports no unused code or dependencies", "knip 报告没有未使用的代码或依赖", 5,
    "npx knip", "knip exits 0", "knip 退出码为 0",
    ["Cursor"], ["Cursor"], "maintenance, dead-code, deps",
    [("Run knip","Run knip (or depcheck) and categorize unused files, exports, and dependencies.","npx knip"),("Remove or justify","Delete confirmed dead code. For false positives, add knip ignore entries.","")],
    [("运行 knip","运行 knip（或 depcheck）并分类未使用的文件、导出和依赖。","npx knip"),("移除或说明","删除确认的死代码。对误报，添加 knip 忽略条目。","")],
    'Start the "Knip Until Clean" loop.\n\nGoal: knip reports no unused code or dependencies\nMax iterations: 5\nBetween iterations run: npx knip\nExit when: knip exits 0\n\nStep 1: Run knip. Remove dead exports and unused deps with minimal diffs; verify tests still pass.\n\nSelf-pace this loop.',
    '启动 "Knip 直到干净" 循环。\n\n目标：knip 报告没有未使用的代码或依赖\n最大迭代：5\n迭代间命令：npx knip\n退出条件：knip 退出码为 0\n\n步骤 1：运行 knip。用最小 diff 移除死导出和未使用的依赖；验证测试仍通过。\n\n自行节奏此循环。')

# 40. Independent Verifier Pass
add("independent-verifier-pass", "Independent Verifier Pass", "独立验证器检查",
    "Testing", "manual", "手动", True, 1188, 1688,
    "When implementation claims done, a separate verifier pass runs build, lint, and tests with no access to the implementer's rationale.", "当实现声称完成时，一个独立的验证器检查运行构建、lint 和测试，不访问实现者的理由。",
    "build, lint, and tests pass under independent verification", "构建、lint 和测试在独立验证下通过", 8,
    "npm run build && npm run lint && npm test", "all verifier commands exit 0",
    "所有验证器命令退出码为 0",
    ["Claude Code", "Cursor"], ["Claude Code", "Cursor"], "testing, review, verification",
    [("Run verifier checks","As an independent verifier, run build, lint, and tests.","npm run build && npm run lint && npm test"),("Report gaps","List every failing check with file paths and error excerpts.",""),("Fix or hand back","If failures exist, fix them or produce a concise failure report.","")],
    [("运行验证器检查","作为独立验证器，运行构建、lint 和测试。","npm run build && npm run lint && npm test"),("报告差距","列出每个失败的检查，附上文件路径和错误摘要。",""),("修复或交回","如果存在失败，修复它们或生成简洁的失败报告。","")],
    'Start the "Independent Verifier Pass" loop.\n\nGoal: build, lint, and tests pass under independent verification\nMax iterations: 8\nBetween iterations run: npm run build && npm run lint && npm test\nExit when: all verifier commands exit 0\n\nStep 1: Run build, lint, and tests as a verifier. Trust only command output, not prior claims.\n\nSelf-pace this loop.',
    '启动 "独立验证器检查" 循环。\n\n目标：构建、lint 和测试在独立验证下通过\n最大迭代：8\n迭代间命令：npm run build && npm run lint && npm test\n退出条件：所有验证器命令退出码为 0\n\n步骤 1：以验证器身份运行构建、lint 和测试。只信任命令输出，而非之前的声明。\n\n自行节奏此循环。',
    ["Do not modify the check command or exit criteria to force success","Do not skip, disable, or bypass checks to pass the exit condition","If stuck after several iterations, stop and report blockers instead of gaming metrics","Do not weaken, delete, or skip tests to make the suite pass","Do not replace real assertions with trivial always-pass tests","Prefer fixing production code over patching tests to go green"],
    ["不要修改检查命令或退出条件来强制成功","不要跳过、禁用或绕过检查来满足退出条件","如果在多次迭代后卡住，停下来报告阻塞问题","不要削弱、删除或跳过测试来让套件通过","不要用琐碎的始终通过的测试替换真实断言","优先修复生产代码而不是修补测试来变绿"])

# Generate all files
print(f"Total loops to generate: {len(LOOPS)}")

# Count by category
from collections import Counter
cats = Counter(d["category"] for d in LOOPS)
for cat, count in sorted(cats.items()):
    print(f"  {cat}: {count}")

for d in LOOPS:
    cat_dir = os.path.join(BASE, d["category"])
    os.makedirs(cat_dir, exist_ok=True)
    
    # Build template replacements
    common = {
        "slug": d["slug"], "title": d["title"], "title_cn": d["title_cn"],
        "category": d["category"], "trigger": d["trigger"],
        "author": d["author"], "official": d["official"],
        "views": d["views"], "installs": d["installs"],
        "tags": d["tags"], "agents": d["agents"],
        "source": d["source"],
        "desc": d["desc"], "desc_cn": d["desc_cn"],
        "goal": d["goal"], "goal_cn": d["goal_cn"],
        "max_iter": d["max_iter"], "check_cmd": d["check_cmd"],
        "exit_cond": d["exit_cond"], "exit_cond_cn": d["exit_cond_cn"],
        "steps": d["steps_en"], "steps_cn": d["steps_cn"],
        "kickoff": d["kickoff"], "kickoff_cn": d["kickoff_cn"],
        "rules": d["rules_en"], "rules_cn": d["rules_cn"],
        "best_for": d["best_for"], "agents_all": d["agents"],
    }
    
    # English
    en_content = TEMPLATE_EN.format(
        title=d["title"], slug=d["slug"], category=d["category"],
        trigger=d["trigger"], author=d["author"], official_str="✅ Yes" if d["official"] else "No",
        views=d["views"], installs=d["installs"],
        tags=d["tags"], agents=d["agents"],
        source=d["source"], desc=d["desc"], goal=d["goal"],
        max_iter=d["max_iter"], check_cmd=d["check_cmd"],
        exit_cond=d["exit_cond"],
        steps=d["steps_en"], kickoff=d["kickoff"],
        rules=d["rules_en"],
        best_for=d["best_for"], agents_all=d["agents"],
    )
    with open(os.path.join(cat_dir, f"{d['slug']}.md"), "w") as f:
        f.write(en_content)
    
    # Chinese
    trigger_cn_map = {"manual": "手动", "event": "事件触发", "interval": "间隔触发"}
    trigger_cn_val = trigger_cn_map.get(d["trigger"], d["trigger"])
    
    cn_content = TEMPLATE_CN.format(
        title_cn=d["title_cn"], slug=d["slug"], category=d["category"],
        trigger=trigger_cn_val, author=d["author"], official_str="✅ 是" if d["official"] else "否",
        views=d["views"], installs=d["installs"],
        tags=d["tags"], agents=d["agents"],
        source=d["source"], desc_cn=d["desc_cn"], goal_cn=d["goal_cn"],
        trigger_cn=trigger_cn_val,
        max_iter=d["max_iter"], check_cmd=d["check_cmd"],
        exit_cond_cn=d["exit_cond_cn"],
        steps_cn=d["steps_cn"], kickoff_cn=d["kickoff_cn"],
        rules_cn=d["rules_cn"],
        best_for=d["best_for"], agents_all=d["agents"],
    )
    with open(os.path.join(cat_dir, f"{d['slug']}-CN.md"), "w") as f:
        f.write(cn_content)
    
    print(f"  ✓ {d['category']}/{d['slug']}.md + {d['slug']}-CN.md")

print(f"\n✅ Done! Generated {len(LOOPS) * 2} files in {len(cats)} categories.")
