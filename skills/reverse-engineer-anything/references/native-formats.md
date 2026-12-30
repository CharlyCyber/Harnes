# Native — build metadata and managed packages

Read this part for Go, model, IL2CPP, Rust, Maven, pyc, BEAM, NuGet, or SQLite metadata. The [index](native-and-artifacts.md) lists all parts.

## Go build metadata

Use `inspect_go_binary` for an explicit local ELF, PE or Mach-O (universal
files need `architecture`) when the
question concerns the embedded compiler version, module/dependency versions,
local replacements, build settings, or static Go string literals packed without
NUL terminators. Pass `include_string_literals: true`
(`--include-string-literals`, optional `max_string_literals` /
`--max-string-literals`) to recover bounded inferred word-aligned `(ptr, len)`
UTF-8 string slices from read-only data and page them through `go`
`string_literals` views. No `open_binary`, Go installation or
target execution is required. The CLI equivalent is `inspect-go-binary PATH`.
Preserve artifact SHA-256, original file ranges, framed module bytes and every
unparsed module-text line. A missing record is an unknown, not proof of a
non-Go binary; observed metadata does not authenticate its claims, and static
`(ptr, len)` string recovery excludes compiler-inlined stack/immediate strings
without proving runtime reachability. Function,
source and type recovery remain a separate native-analysis question. For a
scanner, project the retained parent with `inspect_analysis_view` kind
`cyclonedx`. That document is CycloneDX 1.6, reads no target bytes, and states
`compositions` as incomplete or unknown. See
[CycloneDX dependencies](https://github.com/morluto/rea/blob/main/docs/guides/native/cyclonedx-view.md).

## Model files

Use `inspect_model_artifact` (`inspect-model-artifact PATH`) for local GGUF v2/v3
and safetensors declarations without a model runtime. Header-only mode does not
read weights or establish full-file identity. `hash: "full"` explicitly streams
all bytes. Retained `model-artifact` views page `metadata`, `tensors` and derived
`types`, with exact batch filters and selected fields. Arrays retain typed counts
and eight-element previews; omitted values, unknown types and runtime behavior
stay explicit. See [model files](https://github.com/morluto/rea/blob/main/docs/model-artifacts.md).

## IL2CPP metadata

Use `inspect_il2cpp_metadata` for an explicit local Unity `global-metadata.dat`
(versions 24, 27, 29, 31 and 39) when the question concerns assembly images,
names, member owners, string literals, namespaces or index ranges. No `open_binary`, Unity installation or target
execution is required. The CLI equivalent is `inspect-il2cpp-metadata PATH`.
MCP defaults to counts with complete retained Evidence. Query `sections`,
`images`, `types`, `methods`, `fields`, `properties`, `events`, `parameters` or
`string_literals` through `inspect_analysis_view`; use exact names,
batch indices and selected fields. Row indices are scoped by artifact SHA-256
and collection; page offsets count filtered matches. Parameters support batch
`method_indices` to read one method's parameters directly. Historical reports
without member collections retain unknown counts rather than empty inventories. Preserve
artifact SHA-256 and index widths. Unrecognized magic may mean encryption and
is unsupported, not decrypted. Linking names to `GameAssembly` or
`UnityFramework` code addresses remains a separate native-analysis question.
See [IL2CPP metadata](https://github.com/morluto/rea/blob/main/docs/il2cpp-metadata.md).

## Rust dependency metadata

Use `inspect_rust_binary` for an explicit local ELF, PE, Mach-O (universal
files need `architecture`), or WebAssembly core module when the question
concerns the cargo-auditable crate list embedded in `.dep-v0` (Mach-O:
`__DATA,.dep-v0`; WebAssembly: a custom section). No `open_binary`, Rust
installation, or target execution is required. The CLI equivalent is
`inspect-rust-binary PATH`. Preserve artifact SHA-256, package order,
dependency indices, and the section file range. A missing section is null
metadata, not proof the binary has no dependencies. An omitted package kind
stays null. WebAssembly reports `bits: null` on a `32 | 64 | null` word size;
null means the container declares no word size and must not be coerced to a
number. ELF, PE and Mach-O stay 32 or 64. Components such as
`wasm32-wasip2` output are unsupported. A rustc commit hash is inferred from a
`/rustc/<40-hex>/` path in read-only data or a WebAssembly data section and
does not by itself identify the compiler. Project the retained parent with `inspect_analysis_view`
kind `cyclonedx` for one CycloneDX 1.6 document. Build-kind packages are
`scope: excluded`. See [Rust binaries](https://github.com/morluto/rea/blob/main/docs/rust-binaries.md)
and [CycloneDX dependencies](https://github.com/morluto/rea/blob/main/docs/guides/native/cyclonedx-view.md).

## Maven POM and Gradle module metadata

Use `inspect_maven_gradle_metadata` for an explicit local Maven `pom.xml` or
Gradle `.module` file when the question concerns declared coordinates,
dependency scopes and exclusions, BOM or platform constraints, or unresolved
property and parent references. No `open_binary`, Maven, Gradle, or repository
access is required. The CLI equivalent is `inspect-maven-gradle-metadata PATH`.
Preserve artifact SHA-256, versions as spelled, and `unresolved` entries.
Interpolation and inheritance are not performed. A missing version is not a
resolved BOM selection. See
[Maven POM and Gradle module metadata](https://github.com/morluto/rea/blob/main/docs/maven-gradle-metadata.md).

## CPython pyc files

Use `inspect_python_pyc` for an explicit local CPython 3.7–3.15 `.pyc` when the
question concerns the header magic, PEP 552 source hash or timestamp, nested
code-object names, or bytecode identity. No `open_binary`, Python installation,
or target execution is required. The CLI equivalent is `inspect-python-pyc PATH`.
Preserve artifact SHA-256, the 16-byte header fields, nested code names, and
bytecode SHA-256. Bytecode is not decompiled. A decoded header does not prove
the matching `.py` is present. See [CPython pyc inspection](https://github.com/morluto/rea/blob/main/docs/python-pyc.md).

## Erlang BEAM files

Use `inspect_erlang_beam` for an explicit local `FOR1`/`BEAM` file when the
question concerns IFF chunks, atom names, exports, imports, lambdas, or the
Code header. No `open_binary`, Erlang installation, or bytecode execution is
required. The CLI equivalent is `inspect-erlang-beam PATH`. Preserve artifact
SHA-256, chunk file ranges, 1-based atom indices, and original atom spellings.
Missing optional tables stay null. For a few facts, use `detail: "summary"` with
a `beam` view selecting a collection, exact names/indices and fields; read later
pages from `parent_evidence_id` or the complete Evidence bundle. Same-name
exports retain every arity and original atom index. CLI summary delivery requires
`--evidence_output`. Null table counts remain distinct from decoded empty tables. See
[Erlang BEAM files](https://github.com/morluto/rea/blob/main/docs/erlang-beam.md).

## NuGet packages

Use `inspect_nuget_nupkg` for an explicit local `.nupkg` when the question
concerns package identity, license, repository, dependency groups, or the ZIP
contents inventory. No `open_binary`, restore, feed access, or target execution
is required. The CLI equivalent is `inspect-nuget-nupkg PATH`. Preserve artifact
SHA-256, `.nuspec` fields as present, dependency version ranges as spelled, and
path-derived member roles (`lib`, `ref`, `runtimes`, and the other NuGet folder
conventions). Missing, ambiguous, or malformed `.nuspec` members succeed with
inventory and limitations. Encrypted members are listed and not extracted.
Roles are folder conventions, not restore-time asset selection. See
[NuGet packages](https://github.com/morluto/rea/blob/main/docs/guides/managed/nuget-nupkg.md).

## SQLite snapshots

Use `inspect_sqlite_database` with an explicit local database snapshot for its
schema and optional rows from one exact ordinary table. It requires Node.js
24.x >=24.15 or 26+ with the native `DatabaseSync.limits` API. It also consumes the
existing sibling `-wal`; retain both original digests when citing its result.
Default output is a compact inventory; a selected table expands only its own
schema and samples 20 rows. Select `columns` to avoid irrelevant or large cells,
and request `schema_scope: "database"` only for complete schema details.
Choose `row_limit` when a finite sample is useful and keep truncation and
unspecified row order explicit. Virtual tables, shadow tables and views are
schema facts, not row-read targets. REA inspects private copies and leaves
the source files untouched; obtain a coherent quiescent database/WAL snapshot
before inspection. See [SQLite snapshots](https://github.com/morluto/rea/blob/main/docs/guides/data/sqlite-databases.md).
