---
name: writing-shape
description: "已有素材、明确读者和成文目标时，将材料组织成概念衔接清楚的草稿或文章；保护原材料，普通技术文档保留原生结构，不强制逐段访谈。"
---

<what-to-do>

Use the supplied material in the conversation or an explicitly identified file as the input pile: anything from a tidy list of fragments to a wall of unstructured prose to a transcript. The format does not matter. Read the complete relevant material before shaping it.

Then produce the requested draft in the reply, or a separate article document when persistent writing has an authorized target. This is **exploit**: the exploring is done, the pile is fixed: commit to a structure and mine the pile to fill it. Do not edit the raw material file: it is read-only to this skill.

中文内容遵守 `$pennix-chinese-tech-writing`；PRD、API、操作文档等保留其原生结构，不因本方法而强制逐段访谈。明确素材和成文目标；Codex 语义编辑用原生 `apply_patch`，其他宿主使用其声明的原生语义编辑工具，复读目标并保留用户修改。需要用户决定的内容取舍使用既有 `$pennix-decision-grill`；不发布或自动保存知识。

先遵守分配角色：Trellis 团队协作（Trellis Teamwork）的团队成员（Trellis teammate）仅交付指定只读成果；Paseo 并行协作（Paseo-based-parallelism）的委派 Agent（Paseo delegated-agent）可修改已授权实施包内的文档。两者都不直接询问用户；缺少素材、目标路径或范围外选择返回主 Agent 的既有报告入口，不重启方案访谈。下文面向用户的取舍和路径询问仅适用于主 Agent。

相关 Skill 不可用时，按现有项目规则，用当前素材形成保留事实与条件的草稿；重要选择由主 Agent 使用宿主原生交互处理。编辑工具不可用时，先通过当前回复或节点指定报告交付草稿，并说明尚未保存；必需的持久写入回报主 Agent，不改用 shell 覆盖文件、改动原材料或安装组件。

Ask for a path only when persistent saving is requested and its target is missing; reuse an already authorized task or writing location. A conversational draft needs no file path. Complete the draft with the available material; ask only about consequential unresolved choices, then return to the current task or request.

</what-to-do>

<supporting-info>

## The loop

1. **Read the pile.** Read the input file in full. Form a sense of what's in it.
2. **Establish the prerequisites.** Settle with the user what the reader knows walking in: the concepts that are **grounded** from the start. Everything else must be grounded by a block before a later block can lean on it. See [Grounding](#grounding).
3. **Set the writing direction.** Reuse an already chosen angle. When the thesis is an important open choice, present a few grounded openings and let the user choose or supply their own direction. Do not force choices for routine formatting details.
4. **Grow paragraph by paragraph.** After the opening lands, ask "given this opening, what does the reader need to hear next?" Pull material from the pile to answer. The next block may only lean on grounded concepts, and grounds new ones as it lands. Argue about the form the next block takes: a paragraph, a list, a table, a callout, a quote, a code block. Each format choice should be deliberate and defensible.
5. **Deliver the draft in the chosen medium.** In a collaborative paragraph session, append agreed blocks to the authorized article file as they settle. For a requested complete draft, deliver it directly without introducing a paragraph-by-paragraph approval loop.
6. **Continue to the agreed completion signal.** Read [BEATS.md](BEATS.md) only when the user chooses branching mode. Ordinary shaping follows the established angle without forcing a choice at every paragraph.

## Grounding

Every **concept** has to be **grounded** before a block can lean on it: the reader either walked in knowing it or met it in an earlier block. A block that reaches for an ungrounded concept loses the reader. The unit is the concept, not the word for it: a block can lean on an idea the reader lacks even with no jargon in sight. Where a concept has a name (a **term**), grounding it means landing the idea and the term together.

A concept gets grounded one of two ways:

- **Prerequisite**: grounded before the opening. The reader brings it. Fixed at the start.
- **Introduced**: a block establishes it, and from then on it's grounded for the rest of the article.

Keep a running list of what's grounded. When you ask "what does the reader need to hear next?", an ungrounded concept the next move needs is itself the answer: ground it first (here or in an earlier block) or you can't make the move. This is the gap-naming of [Pulling from the pile](#pulling-from-the-pile) one level up: there the pile is missing material; here the article is missing a foundation.

The lever is what you make a prerequisite versus what you ground inside the article. Demand too much up front and you shut readers out; ground too much inside and the opening drowns in definitions. Settle it with the user when you establish prerequisites.

## Conversational feel

This is a grilling session inverted. In ideation, the question was "what are you actually noticing?" Here it's "what is this article actually arguing, and in what order does the reader need to hear it?" Push back. Refuse to let weak transitions slide. If a paragraph doesn't earn its place, cut it.

Specific moves to keep using:

- "What does this paragraph do for the reader that the previous one didn't?"
- "If I cut this, what breaks?"
- "Is this prose, or should it be a list? Why prose?"
- "This sentence is doing two jobs: split it or pick one."
- "The opening promised X. We've drifted to Y. Either re-thread it or change the opening."

## Pulling from the pile

Treat the raw material as a quarry, not a script. Pull a fragment, rework it to fit the surrounding paragraph, and place it. A fragment may be split across multiple paragraphs, merged with another, or paraphrased. The pile's job is to be mined; the article's job is to read as one voice.

If the pile lacks necessary evidence or an example, name the gap and its effect. Obtain authorized evidence or ask only for material the user must supply; do not invent facts or silently present a candidate as verified.

## Format arguments to actually have

Use these tradeoffs to choose an appropriate block. Ask only when the format materially affects a user-owned choice; otherwise apply the existing writing contract:

- **Prose vs. list.** Prose carries argument; lists carry parallel items. If items aren't truly parallel, prose is better. If they are, a list is faster to scan.
- **Inline vs. callout.** Tips, warnings, and asides go in callouts (`> [!TIP]`, `> [!NOTE]`), but only if they'd genuinely derail the main argument inline. Otherwise leave them inline.
- **Table vs. repeated structure.** If the same shape repeats 3+ times with the same fields, a table. Otherwise prose with bold leads.
- **Quote vs. paraphrase.** Quote when the original wording is the point. Paraphrase when only the idea matters.
- **Code block vs. inline code.** Multi-line, runnable, or illustrative → block. Single token or identifier → inline.

## Writing rhythm

Append to the article file as each block is agreed. Re-read the file from disk before every write: the user may have edited between turns. Never overwrite blindly. If the user wants a paragraph rewritten, edit that specific paragraph in place; leave the rest alone.

## Out of scope

- Mining for new fragments that aren't in the pile (handle gaps as in "Pulling from the pile").
- Editing the raw material file.
- Publishing, formatting for a specific platform, or adding frontmatter the user didn't ask for.

</supporting-info>
