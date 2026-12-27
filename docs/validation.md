# Validation
Run python3 -m unittest discover -s tests -v for structural and installer checks. These do not prove model behavior.
## Manual host acceptance
For each supported host: install into a clean skill directory, restart/refresh, confirm three core skills and the legacy alias are recognized, execute the example tasks, inspect outputs against examples/tasks.md, and test a missing external dependency. Record host version, date, output, pass/fail and evidence. No host should be listed as tested until this is done.
## Release gates
- Three core manifests and one legacy alias. Verify both `arxintera` and `archintera` on a fresh installation and compare routing for the same brief.
- No overwriting existing skills without explicit action.
- Three example tasks pass on Codex and Claude Code.
- Optional integrations tested individually with pinned versions.
- Plugin packaging validated separately before publishing.
