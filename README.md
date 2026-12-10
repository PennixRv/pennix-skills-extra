# pennix-skills-extra

这是 [mattpocock/skills](https://github.com/mattpocock/skills) 的公开精选 fork，面向现有 Pennix/Trellis 工作流补充方法。保留上游原名和主要结构；`collection.json` 是唯一交付清单，限定十项已审核 Skill 并声明路径和许可。来源、适配与同步规则见 [UPSTREAM.md](UPSTREAM.md)。

## 精选内容

| Skill | 用途 | 调用策略 |
| --- | --- | --- |
| [diagnosing-bugs](skills/engineering/diagnosing-bugs/SKILL.md) | 有界诊断、复现、假设、修复和回归验证 | 默认发现策略 |
| [codebase-design](skills/engineering/codebase-design/SKILL.md) | 深模块、接口、seam 和替代设计比较 | 默认发现策略 |
| [prototype](skills/engineering/prototype/SKILL.md) | 用逻辑或界面原型回答具体设计问题 | 默认发现策略 |
| [improve-codebase-architecture](skills/engineering/improve-codebase-architecture/SKILL.md) | 按已选范围提出有证据的架构改进候选 | 默认发现策略 |
| [retro](skills/engineering/retro/SKILL.md) | 依据实际会话与已有设施提出工作流改进候选 | 默认发现策略 |
| [teach](skills/productivity/teach/SKILL.md) | 聚焦教学、练习与反馈；持久课程使用明确学习目录 | 默认发现策略 |
| [wait-what](skills/productivity/wait-what/SKILL.md) | 保留事实和条件，重新解释前一回复 | 默认发现策略 |
| [loop-me](skills/in-progress/loop-me/SKILL.md) | 将工作流思路收敛为可执行规格 | 默认发现策略 |
| [writing-fragments](skills/in-progress/writing-fragments/SKILL.md) | 围绕写作目标收集并保真记录素材 | 默认发现策略 |
| [writing-shape](skills/in-progress/writing-shape/SKILL.md) | 将只读素材形成文章，可选择分支模式 | 默认发现策略 |

桶路径沿用上游组织方式；本 fork 的接纳和调用策略以上表及实际元数据为准。`writing-beats` 的差异方法并入 `writing-shape/BEATS.md`，其余已融合或未接纳项均没有独立 Skill 入口。

按真实问题主动选择，不要求用户点名。方法明确时直接使用；组合、职责不清或五阶段衔接可读取当前宿主声明的 `pennix-workflow-routing`。方法完成后返回当前请求；持久写入、公开发布、安装、自动化和知识保存仍遵守各自授权与原生 owner。

依赖的 Pennix Skill、Trellis 或工具不可用时，各入口给出当前可行的替代步骤：沿现有项目规则、使用已提供的工具和材料，先交对话或指定报告；重要选择交主 Agent 的宿主原生交互。不能替代的复现、视觉或持久写入单独报告缺项，不自动安装、初始化或扩大权限。

## 安装与升级

通过已安装的 `pennix-component-lifecycle` 管理集合。工具固定本仓库提交，读取并独立验证 `collection.json`，再将所列内容安装到独立目录，并共同管理集合、receipt 和命令链接。本仓库不维护安装器或生命周期组件动作。

系统安装不会初始化项目。重要选择、规划授权、项目任务与验收、工具路由、中文写作和知识管理继续遵守既有 Pennix/Trellis 原生入口；本集合补充方法。

## 维护与许可

在已有 PyYAML 的验证环境中运行：

```bash
python3 scripts/verify_collection.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
git diff --check
```

校验覆盖十项成员、非空描述与正文、默认发现策略、逐目录完整 MIT notice、上游来源和融合方法来源，以及入口、支持文件、根与桶索引的 Markdown 文件引用。内部 `$Skill` 名称须指向本清单成员或已核对的 Pennix 入口；外部入口的静态名称有效不代表宿主已安装或模型已采用。链接检查忽略代码示例，不验证远程可达性、HTML 或页内锚点。回归使用临时集合，覆盖改名断链、错来源、空内容、缺依赖和安装目录越界，不读取用户工程。

`collection.json` 的 schema 和安装布局不变，校验器不承担安装器职责。来源发布后，由 Lifecycle owner 核对 catalog 的 `repo`、完整 `ref`、`manifest` 和真实 consumer receipt，再固定新提交并部署；本仓校验通过不代表 catalog 已更新、宿主已发现入口或模型行为已验证。

先人工比较上游差异和被融合方法来源，处理删减冲突并验证，再推送精选提交、更新 lifecycle pin 和升级设备。上游新增项须单独决策，不能因同步自动接纳。每个安装目录保留完整 MIT notice 和维护用 `UPSTREAM.md`。

`docs/`、`.agents/`、`CHANGELOG.md` 和既有 changeset 条目保留上游历史说明，当前方法以十项 `SKILL.md` 及其引用为准；本 fork 使用固定提交分发，已移除完整库 plugin、开发链接 installer 和 npm 发行入口。
