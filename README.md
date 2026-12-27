# ARXINTERA

[<img src="brand/assets/arxintera-05b-red-n.png" alt="ARXINTERA · 界构" width="160" height="160">](brand/README.md)

[ARXINTERA · 界构 · Brand assets / 品牌资产](brand/README.md)

Interdisciplinary design agent framework for architecture, spatial experience, HCI and AI-assisted design.

跨学科设计 Agent 框架，连接建筑、空间体验、品牌与数字交互。

**Status:** v0.1.0 development preview. Agent behavior and host compatibility require validation.

## ArxIxD · Architecture × Interaction Design

[栏目定位与视觉用法 / Series identity](brand/arxixd/README.md) · [研究笔记 / Research](research/arxixd/README.md) · [影像目录 / Episodes](media/arxixd/README.md)

## Skills

| Skill | Purpose |
|---|---|
| [arxintera](skills/arxintera/SKILL.md) | Design methodology and task coordination |
| [spatial-experience](skills/spatial-experience/SKILL.md) | Spatial strategy, customer journey, brand and digital touchpoints |
| [design-critique](skills/design-critique/SKILL.md) | Evidence-based design review and iteration |

## Install / 安装

Clone the repository and run the following from its root. The installer refuses to overwrite existing skills. Python 3 is required.

```sh
git clone https://github.com/Jorgut/archintera.git arxintera
cd arxintera
python3 scripts/install.py --host codex
# or
python3 scripts/install.py --host claude
```

Restart or refresh the agent if needed. Host support depends on the installed version. Ask your agent to use the `arxintera` skill, then describe the design task. Installing these files does not install external integrations or provide model/API access.

### Migrating from ArchIntera / 从旧版迁移

Fresh installs include the `archintera` alias for old prompts. For an existing installation, keep the original skills and copy only `skills/arxintera` into the host’s skills directory if the target is absent. Refresh the host and use `arxintera`. An existing `archintera` copy continues to run its original workflow.

全新安装保留旧调用名 `archintera`。已有安装请保留原目录，确认目标目录中没有同名文件夹后，单独复制 `skills/arxintera` 到宿主的技能目录。刷新后使用 `arxintera`。原有的 `archintera` 仍运行旧版流程。

## Quick start / 快速开始

> Use ARXINTERA to develop a spatial experience strategy for a 30 sqm winter footwear pop-up store. Separate assumptions from verified requirements.

> 使用 ARXINTERA 为30平方米的冬季鞋类快闪店制定空间体验策略，明确假设与已核实条件。

See [examples](examples/tasks.md), [integration contract](docs/integrations.md), and [validation](docs/validation.md).

## Scope / 边界

ARXINTERA coordinates specialist skills; it does not duplicate CAD, architectural calculations or document rendering. It is not a substitute for professional code compliance, engineering or construction approval. External capabilities must be installed and verified independently.

ARXINTERA focuses on research and design methodology. INF. STUDIO is a separate design practice.

## Development

Run `python3 -m unittest discover -s tests -v`. Structural tests do not prove agent behavior. See the validation guide for manual host tests.
