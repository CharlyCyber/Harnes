# Clean-room rebuilds and the rebuild→check loop

Local Harnés addition (not part of the upstream REA skill v63 sync). Own
distillation of the workflow documented by `storytold/craft-anything`
@ `fa670de076be94b472661e4182478af18f7c7237` (`v0.7.0`, 2026-12-08): its
`README.md` (“Clean room or Deep”, responsible use), `docs/claude-code.md`
(builder permissions) and `AGENTS.md` rule 23 (clean-room role separation).
MIT OR Apache-2.0. The Craft Anything engine itself is **not** installed,
registered or verified by this harness; see the opt-in note at the end and
[../../../knowledge/mcps.md](../../../knowledge/mcps.md).

Use this guide only when the request is to **recreate behaviour in a new
build** (“rebuild/clone/recreate this website, app or game”, “make my own
version like X”). It does not replace the evidence routes:

- Explain, compare or decompile a target → the normal REA guides.
- An **AgentEnv bundle** (an environment that answers like the app for
  other agents) → [environments.md](environments.md) /
  [desktop build index](desktop-build.md) (read start first). That is a different deliverable
  from a rebuilt product.
- A **web animation** to clone frame by frame → the video module’s
  capture/compare tooling (`skills/video/scripts/reanimate/compare.ts` in
  this repository): pixel diff and activity-curve timing there; the check
  loop below governs product behaviour, not motion pixels.

## Choose the mode first, in one line

- **Deep** — the default REA posture. Within the user’s declared scope the
  target may be opened, inventoried and decompiled; findings are Evidence.
- **Clean room** — nothing inside the original is read: no code, files,
  page source or install tree. Work only from what is observable: screens
  and windows the user shows or you capture by operating it, visible text,
  measured layout/colour/type/spacing, menus and states opened by
  clicking, and the target’s own runs or self-tests.

Default to clean room when the ask is “build my own version” and copying
code or assets would be a risk, when the licence/provenance of the target
is unclear, or when the user says so. If the mode is genuinely ambiguous,
state the mode you picked in one line and proceed; do not silently mix
them.

## Clean-room protocol (roles)

The guarantee is procedural, not magical: it holds only if these roles
never cross-contaminate.

1. **Observer** operates the target and writes a behaviour specification:
   flows, states, inputs, visible outputs, error cases — plus captures.
   The observer does not write product code for the rebuild.
2. **Builder** writes the new project from the specification and captures
   only. The builder does not operate the original, open its install, or
   read decompiled/disassembled/source material from it. With a single
   agent, use separate sessions/contexts and separate folders (`capture/`
   for evidence inputs, `app/` for the build) and do not carry target
   internals into the builder session.
3. Hard rules in clean-room work:
   - Never bypass DRM, logins, paywalls or anti-cheat; work only in
     instances and accounts the user is entitled to use.
   - Do not copy the original’s logos, photos, texts or other assets
     unless the user confirms ownership or permission; recreate
     placeholders and record the provenance of every asset used.
   - Do not learn from GPL/LGPL/AGPL source in a clean-room build; check
     the licence of anything consulted and write down what was consulted.
   - State at handoff exactly what was **not** read. “Clean room” claimed
     without that statement is not checked.

Tool-enforced refusal exists only on one path (Craft Anything driving
Claude Code in clean-room mode refuses reads of the original’s folder).
Everywhere else — including REA tools driven by hand — this protocol is a
discipline to follow and report, not a sandbox. Say so plainly instead of
implying enforcement.

## Rebuild→check loop

1. **Brief as a checklist.** Turn the request into observable questions:
   features, flows and end states, each with the evidence that would
   settle it. Resolve what the workspace already answers; ask once about
   gaps (target, stack/engine if the project names none, mode).
2. **Baseline capture of the original.** Capture what the check will
   compare against, before building: websites at desktop/tablet/phone
   widths with visible text and layout measurements; apps as window
   captures per state/flow; games as screens plus their own self-test or
   attract/demo run if there is one. Keep captures as evidence inputs.
3. **Build.** Build in the stack the request names (or a sensible
   default) from the specification, with synthetic data where the
   original holds real data. Keep observed behaviour and design choices
   labelled as such (same rule as the main skill).
4. **Check.** Compare build vs baseline item by item. The output is a
   mismatch list: expected (observed in the original) vs actual (observed
   in the build), each linked to its capture/evidence. Resemblance is
   reported as that list — never convert “looks 90% alike” into evidence
   confidence, and never let a similarity score silently pass an item.
5. **Rounds.** Fix listed mismatches and recheck. Stop when the checklist
   closes, the user accepts the remaining listed gaps, or a round stops
   shrinking the list — then report rounds spent and what remains, rather
   than iterating without telling anyone.
6. **Handoff.** What matches, the remaining mismatch list (or “none
   observed within the captures”), unknowns, the mode used, and for clean
   room the not-read statement and asset provenance.

A project folder with `capture/` (baseline), `app/` (the build),
`checks/` (each comparison) and an open-questions inbox keeps the loop
auditable; adopt the shape, not any one tool’s filenames.

## Builder permissions: agree action kinds before building

A builder that runs commands acts with the user’s permissions. Before a
build, agree per kind — allow / ask / refuse — at least for: reading and
writing inside the project, fetching the web, running commands,
**installing dependencies (install scripts execute code: npm lifecycle
scripts, Cargo build scripts, Python packaging; ask per kind, prefer
`--ignore-scripts` where viable, and treat “always allow installs” as
trusting every future dependency)**, touching files outside the project,
pushing/publishing, deletes, and system changes. A builder may tighten
its own permissions mid-run, never loosen them. This gate is separate
from REA’s per-call posture in the main skill: reconstruction runs code
and installs things, so it needs the explicit agreement above.

## Live devices and the alternative engine

- REA’s Android route is static (the APK). Live-phone work (running the
  app on a connected device, UI trees, screenshots) is a different toolset
  — Craft Anything ships one (24 `adb` tools). Treat any live device as
  the environments guide treats a live instance: the user’s own or a
  disposable one, declared scope, no real credentials in chat.
- **Craft Anything as opt-in engine (not installed by this skill).** Its
  pure-Rust disassembler/decompiler can cover Deep inspection when no REA
  provider (Ghidra/IDA/JADX…) is installed, and its `application` /
  `projects` toolsets implement ledger/coverage/claim checks. Conditions
  before any use: early alpha (`v0.7.0`, 2026-12-08), not verified on this
  machine; install only from a GitHub release or
  `cargo install --path apps/craft-anything-cli` (Rust 1.97+);
  `craft-anything-cli setup` writes agent configuration — explicit
  operator authorization first; upstream’s verified builder path is
  Claude Code (its Codex adapter was not yet run on a real install).
  Inventory and status: [../../../knowledge/mcps.md](../../../knowledge/mcps.md).
  Never install it merely to repair an REA registration.
