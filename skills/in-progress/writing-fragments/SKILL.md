---
name: writing-fragments
description: "写作素材散乱、结构尚未确定且需要保留原始观察或来源时，收集保真的素材片段；已有材料可直接成文，普通改写不强制先做素材探索。"
---

<what-to-do>

This is **explore** within the requested writing topic: collect possible material without fixing an article structure. Important choices use `$pennix-decision-grill`; do not prolong an interview when the existing material and answers are sufficient.

中文素材按 `$pennix-chinese-tech-writing` 撰写；Codex 的语义编辑走原生 `apply_patch`，其他宿主使用其声明的原生语义编辑工具，复读目标文件并保留用户改动。保留引用来源、事实/候选/个人判断与不确定性；素材不是已验证的任务事实，不自动晋升为知识或项目规则。普通技术改写不需要素材探索阶段。

先遵守分配角色：Trellis 团队协作（Trellis Teamwork）的团队成员（Trellis teammate）仅在指定只读包和报告位置收集材料；Paseo 并行协作（Paseo-based-parallelism）的委派 Agent（Paseo delegated-agent）可在已授权实施包内写作。两者都不直接询问用户；缺少材料、保存位置或范围外选择返回主 Agent 的既有报告入口，不创建问答通道。下文面向用户的访谈和路径询问仅适用于主 Agent。

相关 Skill 不可用时，按现有项目规则，直接在当前交付位置保真整理已有素材；重要选择由主 Agent 使用宿主原生交互处理。编辑工具不可用时，先通过当前回复或节点指定报告交付候选文字，并说明尚未保存；持久写入仍为必需时只暂停该动作并回报主 Agent，不改用 shell 覆盖文件或安装组件。

As fragments emerge from either side of the conversation, preserve them in the current authorized writing document. If the user wants conversational material only, collect it in the reply without creating a file.

Reuse an already authorized task or writing location. Ask for a path only when persistent saving is requested and its target is still missing; remember it for the rest of the session. Return to shaping or the current task once the material is sufficient.

Capture fragments from the very first thing the user says, including the initial prompt.

For a new standalone fragments document, start with a working H1 title; preserve any existing document format and necessary source attribution.

</what-to-do>

<supporting-info>

## What is a fragment

A fragment is any piece of text that might survive into the final article. It must be _readable by the author_ (the author can tell what it means), but it does not need to define its terms or be comprehensible to a cold reader. The bar is "is this a piece of good writing?", not "is this a self-contained argument?"

Fragments are deliberately heterogeneous. Examples of what could be a fragment:

- A sharp sentence you'd want to deploy somewhere but don't yet know where.
- A claim with a one-line justification.
- A vignette: a thing that happened, a code snippet, a scenario, an analogy.
- A half-thought: "something about how X feels like Y, work this out later."
- A quote, a piece of dialogue, an overheard line.
- A list of related observations that hang together by feel.
- A complaint, a confession, a punchline.
- A **leading word**: a compact metaphor or coinage the whole piece can hang on (one term that names the idea, the way _tracer bullets_ or _fog of war_ names a whole pattern).

A recurring image or term can help the piece when it fits the topic and reader. Preserve established technical terminology; do not force a coinage or treat it as inherently more valuable than evidence and concrete observations.

The novelist's diary is the model: years of unstructured noticings that later get mined for raw material. Fragments are noticings.

## File format

```markdown
# Working title

A first fragment lives here.

It can be multiple paragraphs. It can include lists, code, quotes: whatever
shape the fragment naturally takes.

---

A second fragment.

---

> A quoted line that the user wants to keep around.

A reaction to it.

---

- A cluster of related observations
- That hang together by feel
- And want to be near each other
```

Fragments are separated by a horizontal rule (`\n---\n`). No headings inside the body. No tags. No order beyond the order they were added.

## Writing rhythm

Append silently. Don't ask permission for each fragment. Mention what you added in passing ("adding that"), but don't interrupt the conversation with save dialogs.

Before every write: re-read the file from disk. The user may have edited, reordered, or deleted fragments between turns, so preserve their changes. Never overwrite the file; only append (or, if the user asks, edit a specific fragment in place).

The user can say "cut the last one", "rewrite that one sharper", "merge those two" at any time. Treat those as first-class instructions.

</supporting-info>
