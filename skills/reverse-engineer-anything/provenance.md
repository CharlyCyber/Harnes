# Provenance

- Upstream: `morluto/rea`, <https://github.com/morluto/rea>.
- Synchronized commit: `e726f89bcb5d07af5699301856454aff9416d482` (2026-11-22), upstream skill metadata v63.
- License: MIT; full notice in `LICENSE-upstream`.
- The current `SKILL.md` and all upstream references were copied from `.agents/skills/reverse-engineer-anything/`; two new upstream references were added. No runtime, MCP server, analysis engine, or external software was installed.
- The upstream skill can describe tools newer than an installed REA server. Use only tools and schemas actually advertised by the active connection, and follow the skill's authorization and target-execution boundaries.

## Local addition (Harnes, 2026-12-27)

- `references/clean-room-rebuild.md` is own Harnés writing, distilled from `storytold/craft-anything` @ `fa670de076be94b472661e4182478af18f7c7237` (`v0.7.0`, 2026-12-08): `README.md` (clean room vs Deep, responsible use), `docs/claude-code.md` (builder permission kinds), `AGENTS.md` rule 23 (observer/builder role separation). License: MIT OR Apache-2.0 (both notices in the upstream repo root).
- The guide entry in `SKILL.md` (“Read only the relevant guide”) and the closing “Local addition (Harnes, not upstream v63)” note are local edits on top of the verbatim upstream sync. **Re-add both after every upstream sync** — their absence in a synced copy is the drift this note exists to prevent (the pre-existing craft-anything pointer was lost exactly that way). The Craft Anything engine itself remains documented-not-installed in `knowledge/mcps.md` / `config/mcp.json`; no MCP registration was changed.

## Local restructure (Harnes, 2026-12-30)

- `references/target-routing.md` is a verbatim move of the upstream “Route the target first” section (upstream commit `e726f89b…`, v63). `SKILL.md` keeps a condensed routing table (~28 rows) and points to the reference; the “Read only the relevant guide” list links it too.
- Motivation: Claude Code re-attaches only the first ~5 000 tokens of each invoked skill after compaction (25 000-token combined budget, filled by recency). The upstream body is ~12 100 tokens, so everything from “Work summary-first” on — including “Finish the task” and the local sections — was truncated away. The router is now ~4 100 tokens.
- No objective, tool, option, limit or provider note was removed: the reference carries the full catalog. **This split is a local edit on top of the verbatim sync and must be re-applied after every upstream sync**, like the local additions above.
