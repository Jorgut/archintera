# Integration contract
ArchIntera coordinates, not duplicates, specialist skills. Integrations are optional and not bundled.
| Capability | Candidate repository | Routing |
|---|---|---|
| Architecture workflow | https://github.com/Jorgut/architecture-design-skills | architectural-design-workflow |
| Area and capacity | https://github.com/Jorgut/architecture-design-skills | space-program |
| Visual prompts | https://github.com/Jorgut/architecture-design-skills | arch-prompt |
| UX review | https://github.com/Jorgut/ux-audit-skill | Verify installed skill name before use |
| Presentation | https://github.com/Jorgut/folio | Verify interface before use |
| Design QA | https://github.com/Jorgut/design-roundtrip-qa | Verify interface before use |
| Agent coordination | https://github.com/Jorgut/skill-atlas | Future adapter; verify interface |

Architecture skill names were verified from its README; other links are candidates, not tested integrations.

## Contract
Pass task ID, goal, inputs, constraints, assumptions, output format and acceptance criteria. Receive status (completed/partial/unavailable), artifacts, evidence, unresolved items and validation results. A host without delegation support must execute the workflow directly or explicitly report the missing dependency. Do not install or execute remote code automatically. Preserve user files and avoid duplicate skill names. Pin validated dependency versions before declaring integration supported.

## Architecture integration (reviewed 2026-12-03)
All three upstream SKILL.md files were inspected. Use architectural-design-workflow for drawing/model coordination, space-program for calculations, and arch-prompt for visual prompts. Install complete upstream directories including references; do not copy only manifests. For cross-disciplinary briefs ArchIntera owns the experience brief and final synthesis; the architecture workflow owns technical handoffs. For pure calculation or image prompting use the specialist directly. Return specialist evidence and assumptions unchanged. No automatic delegation is implied: the host must expose the skill. If unavailable, state the gap.

Optional installation (review the upstream code first): clone https://github.com/Jorgut/architecture-design-skills.git separately and follow its README. Install to the same host skill directory. Record the upstream commit with git rev-parse HEAD before validating. Do not overwrite existing skills.
