---
name: retro
description: "用户希望优化执行方法，或当前会话出现值得解释的检索、工具、规则、检查或信息摩擦时，基于实际证据复盘并提出改进；正常收尾不自动复盘，不直接修改环境。"
---

Use a **retrospective** when the requested improvement or evidenced execution friction benefits from reviewing how the work happened. You are suggesting improvements to the coding agent's **environment** to improve future runs. A single high-impact incident can justify this review; do not require repeated failures or add a retrospective to every closeout. Return the evidence and recommendations to the current task or request.

依赖的 Skill 或历史会话入口不可用时，按现有项目规则，仅依据当前对话、已提供的脱敏片段及已授权文件复盘，注明缺少哪段历史会影响结论；不扫描私人会话或初始化检索设施。中文内容保持事实、条件和风险；重要选择由主 Agent 通过宿主原生交互处理，节点只回报主 Agent，不实施环境改动。

## Steps

1. Use `$pennix-chinese-tech-writing` for Chinese technical content. Keep this review separate from implementing its recommendations; bug recurrence prevention remains the project's Trellis break-loop responsibility when applicable.

2. Read only relevant primary evidence for the specified session, defaulting to the current one. Historical conversation retrieval uses `trellis-session-insight` where available; do not sweep all session history or persist raw logs.

3. Look for candidates for improvement in these categories.

- **Navigation**: check the actual search path, existing context-mode/CodeGraph/Windsurf facilities and why they were not used or failed. A pointer or new index is a candidate only when current facilities do not cover the evidenced need; do not initialize an index.
- **Automated checks**: inspect relevant existing checks, CI and guardrails, their actual coverage and failure or non-execution. Recommend reuse, adjustment or a new check only when the observed risk justifies it; absence alone does not prove a defect.
- **Coding standards**: verify the alleged violation against actual requirements and project rules. Mechanical errors may suit an existing deterministic check; judgment requires relevant context and evidence. Name the responsible source repository before suggesting a rule, Hook or CI change; do not create another standards file automatically.
- **Global AGENTS.md**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be streamlined? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **Instruction friction**: identify conflicting, ambiguous or duplicated instructions with examples of their actual effect; do not infer model behaviour or ineffectiveness from wording alone.
- **Information access**: look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. _Use when_ a crucial piece of information was not available to the agent.

4. Present verified candidates in severity order, with evidence, current coverage, uncertainty, responsible component and suggested landing point. Follow the existing Grill/approval route before any protected-target change; do not modify the environment, deploy tools or write knowledge automatically.

## Reference

### Implementation vs Review

For coding work, distinguish implementation from review: implementation explores, writes code and diagnoses failures; review checks the resulting behaviour against the actual requirements and project standards.

Review must follow the connected behaviour, relevant requirements and callers rather than relying on the diff alone. Context pressure depends on the actual review; do not assume a separate reviewer exists or require sub-agents. Both implementation and review follow the applicable project standards.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: hosts load these according to their own discovery and inheritance rules; not every agent loads both. Keep the applicable file focused on stable rules and navigation, and preserve its native generated blocks and source owner.
- Existing project specs and standards: apply when relevant during both implementation and review; preserve their actual ownership and entry points.
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: respect each Skill's discoverable scope and current owner contract. Reference existing methods instead of creating a competing workflow entry.
