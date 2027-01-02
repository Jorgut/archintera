# ARXINTERA

[<img src="brand/assets/arxintera-05b-red-n.png" alt="ARXINTERA · 界构" width="160" height="160">](brand/README.md)

[品牌资产 / Brand assets](brand/README.md) · [ArxIxD](brand/arxixd/README.md) · [VOIDEX.IF](brand/voidex-if/README.md) · [版权与使用 / Copyright & permissions](brand/COPYRIGHT.md)

ARXINTERA brings together interdisciplinary research, human–computer interaction, spatial experiences, AI and digital product design. We develop interactive exhibitions, websites and independent software.

界构从事跨学科研究、人机交互、空间体验、AI 与数字产品设计，开展互动展陈、网站设计及独立软件开发。

## ArxIxD · Film, Animation & Motion Design

**An ARXINTERA Studio.**

ArxIxD 是界构旗下的影像与动画创作工作室，独立承接品牌影片、建筑动画、产品演示与动态设计。工作室制作「建筑 × 交互设计」研究系列和原创影像系列 **VOIDEX.IF**。**void.eclipsee** 是 **VOIDEX.IF** 的前身。

ArxIxD produces brand films, architectural animation, product demos and motion design for clients. Its research series, *Architecture × Interaction Design*, explores how spatial cues shape decisions. Its original film series, **VOIDEX.IF**, began as **void.eclipsee** and explores dreamlike and surreal spaces.

[工作室与署名 / Studio and credits](brand/arxixd/README.md) · [研究笔记 / Research](research/arxixd/README.md) · [原创系列目录 / Film series](media/arxixd/README.md)

<p align="center">
  <a href="brand/voidex-if/README.md"><img src="brand/voidex-if/assets/gate-orange.png" width="35%" alt="VOIDEX.IF · GATE 原橙主标志 / Orange signature"></a>
  <a href="brand/voidex-if/README.md"><img src="brand/voidex-if/assets/gate-carbon.gif" width="62%" alt="VOID.EXIF 变为 VOIDEX.IF 的炭黑片头 / Carbon opening, VOID.EXIF becomes VOIDEX.IF"></a>
</p>

[VOIDEX.IF · 门口的一秒 / One Second at the Door](brand/voidex-if/README.md) · [版权与使用 / Copyright & permissions](brand/COPYRIGHT.md)

## 设计工具 / Design framework

本仓库收录建筑与空间体验研究、影像系列、品牌资料和跨学科设计 Agent 框架。

The framework coordinates specialist skills for architecture, spatial experience, HCI and AI-assisted design. It is a v0.1.0 development preview. Agent behavior and host compatibility require validation.

## Skills

| Skill | Purpose |
|---|---|
| [arxintera](skills/arxintera/SKILL.md) | Design methodology and task coordination |
| [spatial-experience](skills/spatial-experience/SKILL.md) | Spatial strategy, customer journey, brand and digital touchpoints |
| [design-critique](skills/design-critique/SKILL.md) | Evidence-based design review and iteration |

## Install / 安装

Clone the repository and run the following from its root. The installer refuses to overwrite existing skills. Python 3 is required.

```sh
git clone https://github.com/Jorgut/arxintera.git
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

The ARXINTERA framework coordinates specialist skills. It does not duplicate CAD, architectural calculations or document rendering. It is not a substitute for professional code compliance, engineering or construction approval. External capabilities must be installed and verified independently.

ARXINTERA leads research and interaction design. ArxIxD produces commissioned films and animation. [INF. STUDIO](https://github.com/Jorgut/inf-studio) is the separate architecture and interiors practice. See [project credits](brand/arxixd/README.md) for work involving multiple teams.

## Development

Run `python3 -m unittest discover -s tests -v`. Structural tests do not prove agent behavior. See the validation guide for manual host tests.
