# Desktop build — seed and edit

Read this part when building the synthetic seed and making the edit. The [index](desktop-build.md) lists all stages.

## Build the seed and the edit

1. `start_build_computer` with
   `{"source": {"kind": "request", "desktop_entry": ..., "install": ...}}`.
   The first start of an app builds its image, and starts at the same time
   on this host wait for each other; either can take minutes. A failed
   start returns the build's error: fix the request, or stop when the
   install cannot work, and close any `computer_id` the error names.
2. `start_build_capture`. It returns once the app's window is open. A
   `package_lists_error` may stop the capture finding the package's
   sources; the export says when that matters. When the app exits before
   its window opens, the error gives its exit code and the end of its
   stderr, which may name what it lacks, such as an icon loader or a Java
   runtime: close the computer and start a new one with that package in
   `extra_packages` (see [Choose the install](desktop-build-install.md)), or stop as for an install
   this flow cannot do.
   - REA counts a file as the app's document only when the app's window
     title shows its file name or `~/` path. When the title shows something
     else, such as MuseScore's score title, pass the path you will save the
     document at in `state_paths`, relative to the home:
     `{"computer_id": ..., "state_paths": ["Documents/MuseScore3/Scores/Morning_Song.mscz"]}`.
     It need not exist yet. Add the app's settings folder when its name
     differs from the app's, such as `.config/MuseScore`, so the seed keeps
     the dismissed first-run dialogs. Do not pass the document as a launch
     argument to make REA see it: `state_paths` is the way. gLabels' title
     leaves out the file's extension and Grisbi's shows the entity's name,
     so both need it.
   - An app whose document is a folder of pages, such as a Zim notebook
     (`Notebooks/Notes`, a `.txt` file per page), never shows a file in its
     title: pass the folder in `state_paths`. Every page in it is then a
     document, so the bundle opens none at launch and the app starts where
     it keeps its place; check the page the task changes.
3. Make the seed through the app and save it from the app under
   `~/Documents`: build the document in the app, or write its source where
   the app edits its format as text, then save it again from the app. Make
   it look real but synthetic: the thing the task changes, plus a few things
   the change must leave alone. Keep it to one document: the bundle's app
   opens the seed's document at launch only when there is exactly one, and
   otherwise starts on its own screen. For a starting file of the requester's,
   read it here and rebuild it in the app with synthetic data in place of
   personal data; REA cannot copy a file into the computer.
   - An app that keeps its own data and saves after every change, such as
     Osmo's contacts in `~/.local/share/osmo/contacts_records.xml`, has no
     document: that state is the seed. Build it in the app and mark `seed`
     once the app has written. To see whether it has, mark a throwaway
     checkpoint, such as `probe-1`, and read its `changed_files`: up to ten
     files that changed since the checkpoint before, those a window title
     named first, then those under `state_paths` and those the app held
     open, caches last, with `more_changed_files` counting the rest.
   - The app's own compressed format works when it is gzip, such as
     Gnumeric's `.gnumeric`, Dia's `.dia` or Inkscape's `.svgz`: REA reads
     the document inside, and checks point into it as into the same
     document uncompressed. Compression may be off by default: Dia's
     "Compress diagram files" is unticked, which REA reads as plain XML. A format REA reads as binary, such as one
     compressed with xz, has no view: save in a format the app offers that
     REA reads, then reopen the file once and check that a plain Ctrl+S
     keeps that format. When the task is about the app's own binary
     format, such as GIMP's `.xcf` or Blender's `.blend`, keep it and check
     it through a reader (see [Read a binary file with a reader](desktop-build-task.md#read-a-binary-file-with-a-reader)).
4. Only once the seed is saved, `mark_build_checkpoint` with name `seed`.
5. Make the change the task asks for, as a user would, and save it.
6. Only once the change is saved, `mark_build_checkpoint` with name `end`.
   For more tasks in this environment, make each next task's change on top
   of the last as a user would, save it, and mark `end-<task name>`, such as
   `end-add-bread`. Each task is checked at its own end, so its checks must
   not read what a later task changes, and a solving agent starts each from
   the seed, so a task must not need an earlier one done first.
   Then, for each task you can, make a near miss of its change on top, a
   plausible wrong edit such as a typo or a wrong number, save it and mark
   `near-<task name>`: the export refuses a task whose near miss passes every
   check. Take the near misses after the last end, since each later draft
   starts from the end before it.
7. `stop_build_capture`. Read `draft.files` (each file that changed, with
   its net change and its `values`), `draft.task.checks` (suggested
   checks), `draft.guards`, `draft.notes` and `limitations`; each
   `later_drafts` entry is the same for one later task, from the end
   checkpoint before its own, so it shows only that task's change. When
   `draft` is null, read `draft_refusal` first: a missing `seed` or `end`
   checkpoint means capturing again on a new build computer, while a failed
   draft command names its own cause to fix. If a declared secret was used,
   automatic drafting is withheld: write the task manually and export it.
   When `draft.files` is empty,
   `draft.notes` says why:
   - `no_change`: nothing was saved between `seed` and `end`. Capture again
     on a new build computer, and save before marking `end`. When the app
     keeps the task's state only on screen, such as a calculator's result,
     judge the screen instead (see [Judge the screen](desktop-build-task.md#judge-the-screen)).
   - `unowned_changes` with `no_document`: the app saved your document
     where REA did not count it as the app's. Its `files` list what changed,
     with their roles; the document is among them. Close the computer and
     capture again on a new one with that path in `state_paths`; the export
     refuses a check on a file outside the owned paths.
   - `uncheckable_changes`: the app saved the change in dconf, as gedit does
     its preferences, and no check reads dconf. Saving again does not help:
     choose a change the app saves in a file, and capture again on a new
     build computer, or judge the screen (see [Judge the screen](desktop-build-task.md#judge-the-screen)).
   - `unreadable_changes`: a dconf database changed but REA could not read
     it; `error` says why. This is not evidence the app saved there: report
     the error rather than changing the task.

   A note with a `file` says why that file's suggestions are thin:
   - `by_position`: only position names what changed; its `elements` lack
     a naming attribute. Name a record that keeps its fields as child
     elements by one of them, as Osmo's contact by
     `[name=contact][>first_name=Delphine]`, a JSON record by a field
     inside it, `[>data/Title=…]` (`~1` for the `/` inside a pointer), or
     an element by an id its child carries, `[>object@id=…]`; count records
     with `member_count`, `matching` `[name=contact]`; otherwise check an
     ancestor's text, or give the element an id in the app and capture again.
   - `view_state_only`: every change is view state, a renumbered id or a
     time the app stamps, and its `pointers` are the checks kept. The edit
     was likely not saved: capture again and save it before `end`.
   - `long_text`: the element's text is too long to check whole; check a
     phrase in it with `text_contains`.
   - `cut_view` or `unreadable_view`: REA's view holds only part of the
     file, or none a check can read, such as a binary format (step 3). For
     a binary file, read it with a reader (see [Read a binary file with a reader](desktop-build-task.md#read-a-binary-file-with-a-reader)).
