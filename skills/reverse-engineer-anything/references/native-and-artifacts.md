# Native, managed, and packaged artifacts

For release comparisons on one MCP connection, retain `list_procedures` Evidence
from each target and reuse its exact IDs after target switches or `close_binary`.
For a handoff or new process, export the complete bundle and import it there,
including its source closure. `reset_investigation` explicitly clears retained
records; optional `save_path` checkpoints them before clearing.
`match_native_functions` pairs unique exact names and, when supplied,
complete observed body bytes. Reuse optional same-context `list_names`,
`procedure_info`, `read_bytes` and existing `analyze_function` dossiers as
`left_observations`/`right_observations`; an MCP `analyze_function` summary
reply contributes its `parent_evidence_id` as a `retained-evidence` reference,
not the summary itself. Avoid decompiling every function merely to match it. Its summary retains a parent for
`inspect_analysis_view` `function-matches` collections `matches` and `functions`.
Select columns, batch IDs and page individual facts; aliases remain unresolved.
Unpaired observations do not prove additions/removals. Existing matched dossier
pairs include inputs for `compare_functions`; otherwise analyze just chosen pairs.

Aggregate completed comparisons with `find_changed_behavior`, selecting each
comparison's exact `retained-evidence` ID instead of resending full records.
Inline comparison Evidence remains accepted. References belong to the current
server: after handoff, import the original bundle including its source closure.
Do not substitute dossier IDs or summary views. Static differences remain
behavior candidates, with runtime behavior unknown unless separately observed.

For a matching representation refusal, inspect `details.limit` and raise
`native.matching_representation_bytes` with `update_analysis_settings` before
retrying the unchanged MCP request. CLI launch seed:
`REA_NATIVE_MATCHING_REPRESENTATION_BYTES`. The default is 96 MiB; the policy
range is 1 byte to 1 GiB and does not bound process RSS. Keep the complete
inventories: splitting them changes global name/body uniqueness.

## Contents

This guide is split by family. Read the index first, then only the part matching the target; use `target-routing.md` for exact tool options and limits.

| Part | Read when |
| --- | --- |
| [native-apple.md](native-apple.md) | Apple app resources, installation directories, or Apple IPS crash reports |
| [native-pe.md](native-pe.md) | PE signatures, imports, Shell Links, TLS configuration, resources, or exports |
| [native-elf.md](native-elf.md) | ELF notes, DWARF, debug links, dependencies, initializers, unwind data, or offline layout |
| [native-formats.md](native-formats.md) | Go, model, IL2CPP, Rust, Maven, pyc, BEAM, NuGet, or SQLite metadata |
| [native-offline-formats.md](native-offline-formats.md) | WASM, APK signatures, Godot PCK, ESP images/flash, Bun, or Deno executables |
| [native-kernel-crashes.md](native-kernel-crashes.md) | Linux kernel modules, kernel build configuration, or recorded Linux crashes |
| [native-targets.md](native-targets.md) | release exposure, binary hardening, native analysis, Ghidra workflows, or DOS/MZ targets |
| [managed-cli.md](managed-cli.md) | managed PE/CLI assembly inspection |
| [packages-extraction.md](packages-extraction.md) | application bundles, archives, extraction, raw images, or Ghidra function annotations |
