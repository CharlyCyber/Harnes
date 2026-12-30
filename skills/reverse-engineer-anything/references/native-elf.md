# Native — ELF and DWARF

Read this part for ELF notes, DWARF, debug links, dependencies, initializers, unwind data, or offline layout. The [index](native-and-artifacts.md) lists all parts.

## ELF note tables

Use `inspect_elf_notes` for an explicit local ELF32/ELF64 image when the
question concerns PT_NOTE/SHT_NOTE owners or supported note metadata. Treat
FDO package and dlopen fields as producer declarations. No `open_binary` or target execution is required. The CLI equivalent
is `inspect-elf-notes PATH`. Preserve artifact SHA-256, table file ranges,
descriptor hashes, and original owner spellings. A missing table is observed
absence of those declarations, not proof the image never carried notes in
another container. See
[ELF note tables](https://github.com/morluto/rea/blob/main/docs/elf-notes.md).

## DWARF compile units

Use `inspect_dwarf_units` for an explicit local ELF, Mach-O, or PE image when
the question concerns compile-unit source file, compilation directory,
producer, language, or split-DWARF `dwo_name`. No `open_binary` or target
execution is required. The CLI equivalent is `inspect-dwarf-units PATH`. For a
`.dSYM` bundle, pass the DWARF file inside the bundle; the bundle itself is
not opened. Universal Mach-O requires `architecture`. Preserve artifact
SHA-256, section file ranges, and per-unit issues. Absent `.debug_info`
describes this file only and does not establish that a separate debug file is
absent. Partial coverage includes a declared `.debug_info` that was not read,
such as an undecodable section or a `.dwo` object. A present `.gnu_debuglink` is named and not decoded. Child DIEs,
types, line tables, and location expressions are not read. See
[DWARF compile units](https://github.com/morluto/rea/blob/main/docs/guides/native/dwarf-units.md).

## ELF debug files

Use `inspect_elf_debug_link` for an explicit local ELF32/ELF64 image when the
question concerns `.gnu_debuglink`, `.gnu_debugaltlink`, the GNU build-id, or
whether one selected file matches that linkage. No `open_binary` or target
execution is required. The CLI equivalent is `inspect-elf-debug-link PATH`,
with optional `--candidate-path`. Preserve artifact SHA-256, debuglink CRC32,
build-id hex, and the returned lookup path strings. Those strings are not
opened, and a same-directory path is not listed. Pass `candidate_path` only
for a file you already chose. The verdict compares debuglink CRC32 and GNU
build-id; the alt-file build-id is not that comparison. A missing named
section is observed absence only when section names are complete. The
`.gnu_debugdata` xz payload is not decoded. See
[ELF debug files](https://github.com/morluto/rea/blob/main/docs/guides/native/elf-debug-link.md).

## ELF dynamic dependencies

Use `inspect_elf_dependencies` for an explicit local ELF32/ELF64 `ET_EXEC` or
`ET_DYN` image when the question concerns needed libraries, SONAME, rpath /
runpath, GNU symbol versions, or undefined dynamic imports. No `open_binary`,
dynamic loader, or `ldd` is required. The CLI equivalent is
`inspect-elf-dependencies PATH`. Preserve artifact SHA-256, `DT_NEEDED` order
and duplicates, search-path tokens as written, decoded `DT_FLAGS` /
`DT_FLAGS_1`, `PT_INTERP`, GNU version names, and `library@version` joins when
`.gnu.version` names a verneed record. `$ORIGIN`, `$LIB`, and `$PLATFORM` are
not expanded. A missing `PT_DYNAMIC` is observed absence of that inventory,
not proof the image never needed libraries in another container. Relocatable
objects use `inspect_kernel_module`. Core dumps use `inspect_recorded_crash`.
See
[ELF dynamic dependencies](https://github.com/morluto/rea/blob/main/docs/elf-dependencies.md).

## ELF and Mach-O initializer functions

Use `inspect_native_initializers` for an explicit local ELF or Mach-O image
when the question is which functions run before `main` or at exit: ELF
`DT_PREINIT_ARRAY`, `DT_INIT`, `DT_INIT_ARRAY`, `DT_FINI`, `DT_FINI_ARRAY` and
legacy `.ctors`/`.dtors`, or Mach-O `__mod_init_func`, `__init_offsets` and
`__mod_term_func`. Pass `architecture` for a universal Mach-O. The CLI
equivalent is `inspect-native-initializers PATH`. PIE slots are resolved
through RELATIVE, RELR and section relocations, and Mach-O slots through
chained fixups. Keep each entry's `resolution`: `unresolved` means the value was
not established, and `unresolved_import` names an external symbol. Page with
`offset` and `limit`. See
[ELF and Mach-O initializer functions](https://github.com/morluto/rea/blob/main/docs/guides/native/native-initializers.md).

## ELF unwind function ranges

Use `inspect_elf_unwind_ranges` for an explicit local ELF32/ELF64 image when
the question concerns function starts and lengths that survive `strip`, which
functions have an LSDA, or which ranges have no exact symbol. No
`open_binary` or target execution is required. The CLI equivalent is
`inspect-elf-unwind-ranges PATH`. Preserve artifact SHA-256, FDE start and
end, containing section, exact symbol name, CIE index, LSDA, and personality.
Page later ranges with `offset` and `limit`. A missing `.eh_frame` is
observed absence of that declaration and of `PT_GNU_EH_FRAME`, not proof the
image has no functions. Header disagreement is a limitation and does not drop
decoded ranges. `.debug_frame` is reported present or absent and is not
decoded. CFA instructions are counted and not evaluated. Indirect EH pointers
are not dereferenced. See
[ELF unwind function ranges](https://github.com/morluto/rea/blob/main/docs/guides/native/elf-unwind-ranges.md).

## Offline ELF layout

Use `inspect_binary_layout` with an explicit local ELF path for file-backed
sections, symbols, relocations, linkage names, and static mitigation inferences
without opening a disassembler target. When that complete record is already
retained, call `inspect_analysis_view` for a summary, mitigations or linkage
facet, one section or symbol, or a stable page. Do not re-run the decoder to
read a single object.
