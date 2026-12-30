---
name: loop-me
description: "重复活动的触发、输入输出或人工协作需要梳理时，设计有责任、检查点和失败处理的流程规格；单次工程计划不引入自动化、调度器或第二任务系统。"
argument-hint: "An identified recurring activity to specify"
---

Use `$pennix-decision-grill` for consequential choices and produce a workflow specification in the current task or an explicitly chosen existing document location. If no persistent output is requested or authorized, form the specification in the conversation first. Reuse settled decisions and available facts. Writing the specification does not authorize automation, scheduling, deployment or a second task system; edits preserve user content and follow the native text interface. Return to the current request after the repeated process is sufficiently specified.

决策入口不可用时，沿现有项目规则，先在对话或已授权文档中整理触发、输入输出、责任与失败处理；重要未决选择由主 Agent 使用宿主原生交互处理，节点只回报主 Agent。不安装替代组件，不因缺少问答入口而自行批准自动化。

## The loop lens

A **loop** is a repeated activity within the user's requested scope. Use the lens to assess whether specifying it would help; do not interview the user's whole life or introduce unrelated automation candidates by default.

A **workflow** describes one loop: its trigger, inputs, outputs, responsible operators, meaningful failure handling and completion signals. Its specification uses the agreed natural document location, without imposing a `workflows/` directory.

## Vocabulary

A shared language, reached for only when a workflow calls for it: never a checklist. **Mandate nothing structural**: a workflow needs no AI, no checkpoint, and no schedule unless the grilling shows it does.

- **Trigger**: what fires each run, an **event** (a new email, a new issue) or a **schedule** (every morning). Event-triggering is usually the more efficient.
- **Checkpoint**: a human-in-the-loop point where the user is asked to verify or decide. Some workflows have none and run autonomously; some use no AI at all.
- **Checkpoint timing**: prepare evidence before a decision, but ask consequential choices when their answers constrain later work. Place execution reviews where they protect the actual process; do not always defer them to the end.
- **Brief**: what a checkpoint presents, a tight, decision-ready summary (what was produced, why, and a link down to the asset itself), never the raw output. The user reads a brief, not a draft. Speed of review is imperative.

## Definition of done

A workflow spec is ready when its essential choices, operators, interfaces, failure handling and acceptance signals support implementation. Record dynamic facts and reopening conditions; do not explore theoretical questions to prolong the interview. Implementation still follows the project's existing plan/approval path.

涉及费用、期限或重复副作用时，规格须说明实际适用的资源边界、停止／暂停条件、失败责任人，以及中断后的事实核对和恢复方式。复用已有决定，不设通用轮数或虚构预算；关键边界尚未明确则只将相关部分标为未决，不把“未规定总轮数”解释成可无限重试。规格完成不启动循环、定时任务或自动恢复。

## The workspace

- Confirm the specification's actual document location and reuse relevant existing task or process records.
- Preserve evidence, real answers and assumptions there. Do not create a second `NOTES.md`, task ledger or scheduler automatically. A process may use events or schedules, AI or no AI, according to the actual need.
