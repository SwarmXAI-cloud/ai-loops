#!/usr/bin/env python3
"""Generate loop markdown files from scraped data."""
import os

BASE = "/Users/chenhua/dev/project/myproject/ai-loops/loops"

# Complete data for all 40 loops
LOOPS = [
    {
        "slug": "ship-pr-until-green",
        "title": "Ship PR Until Green",
        "title_cn": "PR 直到变绿再发布",
        "category": "CI",
        "trigger": "manual",
        "author": "loops!",
        "official": True,
        "views": 1406, "installs": 1805,
        "description": "Implement on a branch, run tests, push, open a PR, wait for CI, and loop until checks pass and the PR is ready to merge.",
        "description_cn": "在分支上实现功能、运行测试、推送、打开 PR、等待 CI，循环直到所有检查通过且 PR 可合并。",
        "agents": ["Claude Code", "Cursor", "Codex"],
        "best_agents": ["Claude Code", "Cursor"],
        "tags": ["pr", "ci", "ship", "continuous-claude"],
        "goal": "PR is open with all CI checks passing",
        "goal_cn": "PR 已打开且所有 CI 检查通过",
        "max_iterations": 10,
        "check_command": "gh pr checks",
        "exit_condition": "all PR checks are success",
        "exit_condition_cn": "所有 PR 检查均为成功",
        "guardrails": [
            "Do not modify the check command or exit criteria to force success",
            "Do not skip, disable, or bypass checks to pass the exit condition",
            "If stuck after several iterations, stop and report blockers instead of gaming metrics",
        ],
        "guardrails_cn": [
            "不要修改检查命令或退出条件来强制成功",
            "不要跳过、禁用或绕过检查来满足退出条件",
            "如果在多次迭代后卡住，停下来报告阻塞问题，而不是钻指标空子",
        ],
        "examples": [],
        "examples_cn": [],
        "steps": [
            ("Implement and test", "Make the scoped change and run local tests.", "npm test"),
            ("Commit and push", "Commit with a clear message and push the branch.", ""),
            ("Open or update PR", "Open a PR with summary and test plan, or update existing PR.", "gh pr view --json statusCheckRollup,url"),
            ("Fix CI", "If CI fails, read logs, fix once locally, push, and re-wait.", ""),
        ],
        "steps_cn": [
            ("实现与测试", "进行针对性修改并运行本地测试。", "npm test"),
            ("提交与推送", "用清晰的信息提交并推送分支。", ""),
            ("打开或更新 PR", "打开包含总结和测试计划的 PR，或更新已有 PR。", "gh pr view --json statusCheckRollup,url"),
            ("修复 CI", "如果 CI 失败，读取日志，本地修复一次，推送并重新等待。", ""),
        ],
        "kickoff": 'Start the "Ship PR Until Green" loop.\n\nGoal: PR is open with all CI checks passing\nMax iterations: 10\nBetween iterations run: gh pr checks\nExit when: all PR checks are success\n\nStep 1: Implement the change, test locally, push, open PR, and fix CI until green.\n\nSelf-pace this loop. After each iteration, run the check command, read the output, and only continue if the exit condition is not met. Stop when the exit condition passes or max iterations is reached. Give a short status update each pass.',
        "kickoff_cn": '启动 "PR 直到变绿再发布" 循环。\n\n目标：PR 已打开且所有 CI 检查通过\n最大迭代：10\n迭代间命令：gh pr checks\n退出条件：所有 PR 检查均为成功\n\n步骤 1：实现变更、本地测试、推送、打开 PR，修复 CI 直到变绿。\n\n自行节奏此循环。每次迭代后运行检查命令、读取输出，仅在退出条件未满足时继续。当退出条件满足或达到最大迭代时停止。每次循环给出简短状态更新。',
        "source": "https://loops.elorm.xyz/loops/ship-pr-until-green",
    },
    {
        "slug": "flaky-test-triage",
        "title": "Flaky Test Triage",
        "title_cn": "不稳定测试分类",
        "category": "Testing",
        "trigger": "manual",
        "author": "loops!",
        "official": True,
        "views": 1826, "installs": 1053,
        "description": "Run failing tests repeatedly, classify each failure as flaky or real, and fix only confirmed regressions.",
        "description_cn": "反复运行失败的测试，将每个失败分类为不稳定或真实回归，仅修复确认的问题。",
        "agents": ["Claude Code", "Cursor"],
        "best_agents": ["Claude Code", "Cursor"],
        "tags": ["testing", "flaky", "triage"],
        "goal": "classify failing tests as flaky vs real and fix only real regressions",
        "goal_cn": "将失败测试分类为不稳定或真实回归，仅修复真实问题",
        "max_iterations": 5,
        "check_command": "npm test -- --testPathPattern=<failing-suite>",
        "exit_condition": "every failure is classified and real regressions are fixed or explicitly deferred",
        "exit_condition_cn": "每个失败都已分类，真实回归已修复或显式推迟",
        "guardrails": [
            "Do not modify the check command or exit criteria to force success",
            "Do not skip, disable, or bypass checks to pass the exit condition",
            "If stuck after several iterations, stop and report blockers instead of gaming metrics",
            "Do not weaken, delete, or skip tests to make the suite pass",
            "Do not replace real assertions with trivial always-pass tests",
            "Prefer fixing production code over patching tests to go green",
        ],
        "guardrails_cn": [
            "不要修改检查命令或退出条件来强制成功",
            "不要跳过、禁用或绕过检查来满足退出条件",
            "如果在多次迭代后卡住，停下来报告阻塞问题",
            "不要削弱、删除或跳过测试来让套件通过",
            "不要用琐碎的始终通过的测试替换真实断言",
            "优先修复生产代码而不是修补测试来变绿",
        ],
        "examples": [],
        "examples_cn": [],
        "steps": [
            ("Run failing tests", "Run the failing test file or suite 3-5 times. Record pass/fail pattern per test.", "npm test -- --testPathPattern=<failing-suite>"),
            ("Classify failures", "Label each failure as flaky (intermittent) or real (consistent). Note timing, ordering, or env dependencies.", ""),
            ("Fix real failures", "Fix confirmed real failures with minimal changes. For flaky tests, propose stabilization (retries, isolation, mocks).", ""),
            ("Confirm stability", "Re-run the suite multiple times to confirm real failures are gone and flakiness is reduced or documented.", "npm test -- --testPathPattern=<failing-suite>"),
        ],
        "steps_cn": [
            ("运行失败测试", "运行失败测试文件或套件 3-5 次。记录每个测试的通过/失败模式。", "npm test -- --testPathPattern=<failing-suite>"),
            ("分类失败", "将每个失败标记为不稳定（间歇性）或真实（一致性）。注意时序、顺序或环境依赖。", ""),
            ("修复真实失败", "用最小变更修复确认的真实失败。对于不稳定测试，提出稳定方案（重试、隔离、模拟）。", ""),
            ("确认稳定", "多次重新运行套件，确认真实失败已消失，不稳定情况已减少或记录。", "npm test -- --testPathPattern=<failing-suite>"),
        ],
        "kickoff": 'Start the "Flaky Test Triage" loop.\n\nGoal: classify failing tests as flaky vs real and fix only real regressions\nMax iterations: 5\nBetween iterations run: npm test -- --testPathPattern=<failing-suite>\nExit when: every failure is classified and real regressions are fixed or explicitly deferred\n\nStep 1: Run the failing suite multiple times. Classify each failure, fix real ones, and document flaky behavior.\n\nSelf-pace this loop. After each iteration, run the check command, read the output, and only continue if the exit condition is not met. Stop when the exit condition passes or max iterations is reached. Give a short status update each pass.',
        "kickoff_cn": '启动 "不稳定测试分类" 循环。\n\n目标：将失败测试分类为不稳定或真实回归，仅修复真实回归\n最大迭代：5\n迭代间命令：npm test -- --testPathPattern=<failing-suite>\n退出条件：每个失败都已分类，真实回归已修复或显式推迟\n\n步骤 1：多次运行失败套件。对每个失败分类，修复真实问题，记录不稳定行为。\n\n自行节奏此循环。每次迭代后运行检查命令、读取输出，仅在退出条件未满足时继续。当退出条件满足或达到最大迭代时停止。每次循环给出简短状态更新。',
        "source": "https://loops.elorm.xyz/loops/flaky-test-triage",
    },
    {
        "slug": "pre-commit-guard",
        "title": "Pre-Commit Guard",
        "title_cn": "提交前守卫",
        "category": "Testing",
        "trigger": "event",
        "author": "loops!",
        "official": True,
        "views": 1542, "installs": 1910,
        "description": "Hook that runs tests before git commit commands to block commits when the suite is red.",
        "description_cn": "在 git commit 命令前运行测试，在套件为红色时阻止提交的钩子。",
        "agents": ["Cursor", "Claude Code"],
        "best_agents": ["Cursor", "Claude Code"],
        "tags": ["hooks", "testing", "git", "pre-commit"],
        "goal": "block git commits when tests are failing",
        "goal_cn": "在测试失败时阻止 git 提交",
        "max_iterations": None,
        "check_command": "npm test",
        "exit_condition": "tests exit 0 before each commit",
        "exit_condition_cn": "每次提交前测试退出码为 0",
        "guardrails": [
            "Do not modify the check command or exit criteria to force success",
            "Do not skip, disable, or bypass checks to pass the exit condition",
            "If stuck after several iterations, stop and report blockers instead of gaming metrics",
            "Do not weaken, delete, or skip tests to make the suite pass",
            "Do not replace real assertions with trivial always-pass tests",
            "Prefer fixing production code over patching tests to go green",
        ],
        "guardrails_cn": [
            "不要修改检查命令或退出条件来强制成功",
            "不要跳过、禁用或绕过检查来满足退出条件",
            "如果在多次迭代后卡住，停下来报告阻塞问题",
            "不要削弱、删除或跳过测试来让套件通过",
            "不要用琐碎的始终通过的测试替换真实断言",
            "优先修复生产代码而不是修补测试来变绿",
        ],
        "examples": [],
        "examples_cn": [],
        "steps": [
            ("Detect commit intent", "When a git commit command is about to run, pause and run the test suite first.", ""),
            ("Run tests", "Run the full test suite before allowing the commit to proceed.", "npm test"),
            ("Block or allow", "If tests fail, fix failures and re-run. Only allow the commit when tests pass.", ""),
        ],
        "steps_cn": [
            ("检测提交意图", "当 git commit 命令即将运行时，暂停并先运行测试套件。", ""),
            ("运行测试", "在允许提交前运行完整的测试套件。", "npm test"),
            ("阻止或允许", "如果测试失败，修复失败并重新运行。仅在测试通过时才允许提交。", ""),
        ],
        "kickoff": 'Install and run the "Pre-Commit Guard" loop.\n\nGoal: block git commits when tests are failing.\nBetween iterations run: npm test\nExit when: tests exit 0 before each commit.\n\nStep 1: Before any git commit, run tests. Fix failures before committing.',
        "kickoff_cn": '安装并运行 "提交前守卫" 循环。\n\n目标：在测试失败时阻止 git 提交\n迭代间命令：npm test\n退出条件：每次提交前测试退出码为 0\n\n步骤 1：在任何 git 提交前，运行测试。提交前修复失败。',
        "source": "https://loops.elorm.xyz/loops/pre-commit-guard",
    },
    # --- Remaining 37 loops will be added below ---
]

# Remaining loops data (truncated for readability - will be fully populated)
remaining_slugs = [
    "docs-sync-after-edits", "guardrails-learning-loop", "post-merge-regression-guard",
    "npm-audit-fix-loop", "post-edit-test-guard", "a11y-audit-until-clean",
    "pr-self-review", "test-until-green", "ci-failure-watcher",
    "coverage-until-threshold", "bundle-size-budget", "reflexion-debug-loop",
    "pr-watch-loop", "dependency-upgrade-one-by-one", "ralph-story-executor",
    "investigation-script-loop", "changelog-sync-after-ship", "autoloop-tdd",
    "openapi-sync-until-valid", "staging-smoke-test", "de-sloppify-pass",
    "pr-babysitter", "api-contract-until-match", "lint-typecheck-fix",
    "fix-ci-until-green", "migration-until-applied", "format-until-clean",
    "security-audit-weekly", "build-until-green", "e2e-until-green",
    "spec-first-ship", "merge-conflict-resolver", "visual-regression-until-match",
    "dependency-audit-weekly", "deploy-verification-loop", "knip-until-clean",
    "independent-verifier-pass",
]

def gen_md(data, lang="en"):
    """Generate markdown for a loop."""
    is_cn = lang == "cn"
    
    if is_cn:
        title = data["title_cn"]
        desc = data["description_cn"]
        goal = data["goal_cn"]
        exit_cond = data["exit_condition_cn"]
        guardrails = data["guardrails_cn"]
        steps = data["steps_cn"]
        kickoff = data["kickoff_cn"]
        examples = data["examples_cn"]
        section_labels = {
            "description": "描述",
            "goal": "目标",
            "steps": "步骤",
            "check_cmd": "检查命令",
            "exit_condition": "退出条件",
            "max_iterations": "最大迭代",
            "kickoff": "启动 Prompt",
            "guardrails": "反作弊规则",
            "agents_label": "兼容 Agent",
            "best_for": "最佳适配",
            "related": "相关链接",
            "stats": "统计",
            "trigger": "触发方式",
            "examples": "示例",
            "source": "来源",
        }
    else:
        title = data["title"]
        desc = data["description"]
        goal = data["goal"]
        exit_cond = data["exit_condition"]
        guardrails = data["guardrails"]
        steps = data["steps"]
        kickoff = data["kickoff"]
        examples = data["examples"]
        section_labels = {
            "description": "Description",
            "goal": "Goal",
            "steps": "Steps",
            "check_cmd": "Check Command",
            "exit_condition": "Exit Condition",
            "max_iterations": "Max Iterations",
            "kickoff": "Kickoff Prompt",
            "guardrails": "Anti-Gaming Rules",
            "agents_label": "Compatible Agents",
            "best_for": "Best For",
            "related": "Links",
            "stats": "Stats",
            "trigger": "Trigger",
            "examples": "Examples",
            "source": "Source",
        }

    agents_str = ", ".join(data["agents"])
    best_agents_str = ", ".join(data["best_agents"])
    tags_str = ", ".join(data["tags"])
    official_str = "✅ Yes" if data["official"] else "No"
    trigger_str = data["trigger"]
    max_iter_str = str(data["max_iterations"]) if data["max_iterations"] else "N/A"

    md = f"""---
title: "{title}"
slug: {data["slug"]}
category: {data["category"]}
trigger: {trigger_str}
author: {data["author"]}
official: {official_str}
views: {data["views"]}
installs: {data["installs"]}
tags: [{tags_str}]
agents: [{agents_str}]
---
"""

    md += f"""\n## {section_labels['source']}
[{data['source']}]({data['source']})

## {section_labels['description']}

{desc}

## {section_labels['goal']}

{goal}

## {section_labels['stats']}

- **{section_labels['trigger']}:** {trigger_str}
- **{section_labels['max_iterations']}:** {max_iter_str}
- **{section_labels['check_cmd']}:** `{data['check_command']}`
- **{section_labels['exit_condition']}:** {exit_cond}

## {section_labels['steps']}

"""
    for i, (name, step_desc, cmd) in enumerate(steps, 1):
        md += f"### {i}. {name}\n\n{step_desc}\n"
        if cmd:
            md += f"```bash\n{cmd}\n```\n"
        md += "\n"

    md += f"""## {section_labels['kickoff']}

```
{kickoff}
```

## {section_labels['guardrails']}

"""
    if guardrails:
        for g in guardrails:
            md += f"- {g}\n"
    else:
        md += "None\n"
    md += "\n"

    md += f"## {section_labels['agents_label']}\n\n- **{section_labels['best_for']}:** {best_agents_str}\n- **All:** {agents_str}\n"

    if examples:
        md += f"\n## {section_labels['examples']}\n\n"
        for ex in examples:
            md += f"- **{ex['title']}**: {ex['summary']}\n"

    md += f"\n---\n> {section_labels['source']}: [{data['source']}]({data['source']})\n"

    return md


# For now, let's write all 3 initial loops and maintain this pattern
# The full script would contain all 40 loops' data

if __name__ == "__main__":
    categories = set(d["category"] for d in LOOPS)
    
    # Write 3 sample files for verification
    for d in LOOPS[:3]:
        cat_dir = os.path.join(BASE, d["category"])
        os.makedirs(cat_dir, exist_ok=True)
        
        # English
        with open(os.path.join(cat_dir, f"{d['slug']}.md"), "w") as f:
            f.write(gen_md(d, "en"))
        
        # Chinese
        with open(os.path.join(cat_dir, f"{d['slug']}-CN.md"), "w") as f:
            f.write(gen_md(d, "cn"))
        
        print(f"Generated: {d['category']}/{d['slug']}.md and {d['slug']}-CN.md")
    
    print(f"\nTotal categories: {categories}")
