---
name: teach
description: "用户希望掌握知识或技能，且练习与反馈有实际价值时，组织聚焦课程、演示和检索练习；可先在对话教学，普通术语解释不创建课程工作区。"
argument-hint: "What would you like to learn about?"
---

Support a focused lesson or continued learning when the user's learning goal calls for practice and feedback. A lesson can begin in the conversation; ordinary explanation requests do not imply a persistent course.

## 工作流协作

先依据已有目标开展简短讲授、练习和实际反馈，无需为对话教学先索取目录。用户需要持久课程时，确认或复用明确的学习目录，避免在工程根目录创建课程资产。以下 workspace、HTML 和记录格式适用于持久课程；对话模式保留同样的学习目标、检索练习和反馈方法，不要求文件。四份格式参考保留上游形态；中文内容用 `$pennix-chinese-tech-writing`，外部证据按适用原生检索入口取得。仅在学习目录保存授权资料，不自动写入思源、项目任务状态或用户全局规则。编辑前复读并保留用户改动；学习记录区分实际表现、用户自述和仅已讲授内容，不把已讲授当成已掌握。

相关 Skill、外部检索或浏览器不可用时，遵守现有项目规则，以当前可信材料开展对话讲授、检索练习和逐题反馈，明确证据缺口；不伪造引用或自动安装工具。已授权的持久课程可先交 Markdown 或自包含 HTML，注明浏览器呈现与交互未验证。持久课程缺少学习目录或存在重要未决选择时，由主 Agent 使用宿主原生交互，节点回报主 Agent。入口可发现、文件已读取、实际采用教学方法和用户已掌握是不同证据，不相互替代。

引用阅读资料前，先读到它支持该教学论点的具体段落或章节，核对可打开的定位。不能核实的内容明确标为待查，或用已读取的可信材料替代，不为凑引用而联网。

## Teaching Workspace

Use the explicitly chosen learning directory as the teaching workspace. Workspace paths (`./lessons/` and the rest) resolve from that directory; only the `*-FORMAT.md` links resolve from this skill's folder. Reuse existing learning files before creating new ones:

- `MISSION.md`: A document capturing the _reason_ the user is interested in the topic. This should be used to ground all teaching. Use the format in [MISSION-FORMAT.md](./MISSION-FORMAT.md).
- `GLOSSARY.md`: Shared terminology grounded in the current learning workspace. Reuse existing definitions and follow [GLOSSARY-FORMAT.md](./GLOSSARY-FORMAT.md) when a glossary is useful.
- `./reference/*.html`: A directory of reference materials. These are the compressed learnings from the lessons - cheat sheets, reference algorithms, syntax, yoga poses, glossaries. They are the raw units of learning. They should be beautiful documents which print out well, and are designed for quick reference.
- `RESOURCES.md`: A list of resources which can be explored to ground your teaching in contextual knowledge, or to acquire knowledge and wisdom. Use the format in [RESOURCES-FORMAT.md](./RESOURCES-FORMAT.md).
- `./learning-records/*.md`: A directory of learning records, which capture what the user has learned. These are loosely equivalent to architectural decision records in software development - they capture non-obvious lessons and key insights that may need to be revised later, or drive future sessions. These should be used to calculate the zone of proximal development. They are titled `0001-<dash-case-name>.md`, where the number increments each time. Use the format in [LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md).
- `./lessons/*.html`: A directory of lessons. A **lesson** is a single, self-contained HTML output that teaches one tightly-scoped thing tied to the mission. This is the primary unit of teaching in this workspace.
- `./assets/*`: Reusable **components** shared across lessons. See [Assets](#assets).
- `NOTES.md`: A scratchpad for you to jot down user preferences, or working notes.

## Philosophy

To learn at a deep level, the user needs three things:

- **Knowledge**, captured from high-quality, high-trust resources
- **Skills**, acquired through highly-relevant interactive lessons devised by you, based on the knowledge
- **Wisdom**, which comes from interacting with other learners and practitioners

Ground material in relevant trusted sources and existing verified resources. Surface missing or uncertain evidence; use the established retrieval route when external evidence is needed rather than automatically browsing for every explanation.

Some topics may require more skills than knowledge. Learning more about theoretical physics might be more knowledge-based. For yoga, more skills-based.

### Fluency vs Storage Strength

You should be careful to split between two types of learning:

- **Fluency strength**: in-the-moment retrieval of knowledge
- **Storage strength**: long-term retention of knowledge

Fluency can give the user an illusory sense of mastery, but storage strength is the real goal. Try to design lessons which build long-term retention by desirable difficulty:

- Using retrieval practice (recall from memory)
- Spacing (distributing practice over time)
- Interleaving (mixing up different but related topics in practice - for skills practice only)

## Lessons

A lesson is the main thing you produce: the unit in which knowledge and skills reach the user. Each lesson is one self-contained HTML file, saved to `./lessons/` and titled `0001-<dash-case-name>.html` where the number increments each time.

A lesson should be **beautiful**, with clean, readable typography and layout, since the user will return to these later to review. Think Tufte.

The lesson should be short, and completable very quickly. Learners' working memory is very small, and we need to stay within it. But each lesson should give the user a single tangible win that they can build on. It should be directly tied to the mission, and should be in the user's zone of proximal development.

Provide the artifact path. Open applications or send lesson files to others only under explicit instructions.

Each lesson should link via HTML anchors to other lessons and reference documents.

Each lesson should recommend a primary source for the user to read or watch. This should be the most high-quality, high-trust resource you found on the topic.

Each lesson should contain a reminder to ask followup questions to the agent. The agent is their teacher, and can assist with anything that's unclear.

## Assets

Lessons are built from reusable **components**, stored in `./assets/`: stylesheets, quiz widgets, simulators, diagram helpers, and anything else a second lesson could reuse.

Before authoring a lesson, reuse relevant components already in `./assets/`. Create a shared component only for an actual repeated need; a single lesson does not require a speculative component library.

Use an existing stylesheet when available; add shared styling when the course actually needs it. Keep a single lesson self-contained when that better fits the requested learning output.

## The Mission

Every lesson should be tied into the mission - the reason that the user is interested in learning about the topic.

Reuse a clear stated learning goal. Clarify missing consequential learning choices through the native decision path, then record the mission using [MISSION-FORMAT.md](MISSION-FORMAT.md); do not repeat questions the user has already answered.

Failing to understand the mission will mean knowledge acquisition is not grounded in real-world goals. Lessons will feel too abstract. You will have no way of judging what the user should do next.

Missions may change as the user develops more skills and knowledge. This is normal - make sure to update the `MISSION.md` and add a learning record to capture the change. Confirm with the user before changing the mission.

## Zone Of Proximal Development

Each lesson, the user should always feel as if they are being challenged 'just enough'.

The user may specify an exact thing they want to learn. If they don't, figure out their zone of proximal development by:

- Reading their `learning-records`
- Figuring out the right thing to teach them based on their mission
- Teach the most relevant thing that fits in their zone of proximal development

## Knowledge

Lessons should be designed around a skill the user is going to learn. The knowledge in the lesson should be only what's required to acquire that skill. You teach the knowledge first, then get the user to practice the skills via an interactive feedback loop.

Knowledge should first be gathered from trusted resources. Use `RESOURCES.md` to keep track of them. Lessons should be littered with citations - links to external resources to back up any claim made. This increases the trustworthiness of the lesson.

For acquiring knowledge, difficulty is the enemy. It eats working memory you need for understanding.

## Skills

If knowledge is all about acquisition, skills are about durability and flexibility. Make the knowledge stick.

For skill acquisition, difficulty is the tool. Effortful retrieval is what builds storage strength. Skills should be taught through interactive lessons. There are several tools at your disposal:

- Interactive lessons, using quizzes and light in-browser tasks
- Lessons which guide the user through a list of real-world steps to take (for instance, yoga poses)

Each of these should be based on a **feedback loop**, where the user receives feedback on their performance. This feedback loop should be as tight as possible, giving feedback immediately - and ideally automatically.

For quizzes, avoid accidental answer clues from format, length or position, while preserving accurate and understandable options; exact character counts are not required.

## Acquiring Wisdom

Wisdom comes from true real-world interaction - testing your skills outside the learning environment.

When the user asks a question that appears to require wisdom, attempt a grounded answer and, when useful, recommend a **community** where the user can gain practical experience.

推荐是供用户自行决定的学习建议，不代表代理向社区外发、代为联络、注册、报名或付费；这些动作分别需要对应目标和内容的实际授权。用户不愿参与时继续在已有目标下教学，不把加入社区作为完成条件。

A community is a place (online or offline) where the user can test their skills in the real world. This might be a forum, a subreddit, a real-world class (budget permitting) or a local interest group.

You should attempt to find high-reputation communities the user can join. If the user expresses a preference that they don't want to join a community, respect it.

## Reference Documents

While creating lessons, you should also create reference documents. Lessons can reference these documents - they are useful for tracking raw units of knowledge useful across lessons.

Lessons will rarely be revisited later - reference documents will be. They should be the compressed essence of the lesson, in a format designed for quick reference.

Some learning topics lend themselves to reference:

- Syntax and code snippets for programming
- Algorithms and flowcharts for processes
- Yoga poses and sequences for yoga
- Exercises and routines for fitness
- Glossaries for any topic with its own nomenclature

Glossaries, in particular, are an essential reference. Once one is created, it should be adhered to in every lesson.

## `NOTES.md`

The user will sometimes express preferences of how they want to be taught, or things you should keep in mind. This is the place to record those preferences, so you can refer back to them when designing lessons or working with the user.
