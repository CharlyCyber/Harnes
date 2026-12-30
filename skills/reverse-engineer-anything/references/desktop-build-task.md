# Desktop build — write the task

Read this part when writing the task, readers, and checks. The [index](desktop-build.md) lists all stages.

## Write the task

Write `{"name", "prompt", "checks"}` from the draft and what you did, one
per task, each with its own name.

- `name`: lowercase letters, digits and hyphens, not `smoke`.
- `prompt`: what the requester wants, in their words and the app's terms,
  starting with the app's name, naming the document as a user would and
  ending with saving it: "In Inkscape, change the poster's headline in
  Documents/poster.svg to Summer Bake Sale and save it." Name the app: the
  solving agent's own shell cannot see the computer's files, and the app's
  name sends it to the screen. Leave saving out for an app that saves on its own, after every change
  or a few seconds after the last one, such as Osmo or Gnote: grading waits
  until the app's files have held for 3 s, so the solving agent need not
  wait for the save. A save more than 3 s after the agent stops is still
  missed; name such an app in the report. Never say how the file stores it,
  and never give the checks.
- Checks are file-based: content checks that prove the edit, never only that
  a file exists or changed. Start from the suggestions; keep those that say
  what the user did and drop what follows from how the app saves.
- Compare exact values, so a typo or a wrong number fails.
- Read each file's `values` before writing checks: every value the change
  added, changed and removed, with `before` and `after` (an uncut scalar, or
  a preview cut at 600 characters) at the pointer a check names it by. Copy
  the pointer. Copy `after` into `value` only when it is an uncut scalar: a
  string without a trailing `…`, a number, or a boolean. Compact XML and a
  JSON array or object are preview strings, so a `value_equals` check needs
  the structured value from the file's view, and element text uses
  `text_equals` or `text_contains`.
  Only XML files, archives, JSON and key files have values: a text file's
  or SQLite database's `change` already lists its lines and rows.
  `refers_to` says what a number or id stands for, such as `category="44"`
  naming `<cat key="44" name="Groceries"/>`, or a new KMyMoney
  transaction's splits naming their account and payee; use it for the
  prompt's words. `alternatives` gives a changed value's pointer by the
  element's other names, such as a label beside an id, to pick another key
  without another export.
  Skip entries whose `note` is `by_position` (no check can use that
  pointer) or noise (`view_state`, `renumbered`, `volatile`,
  `timestamp`, `upkeep`, `layout`). `values_cut` means a limit left some out.
- Select elements by what they hold, never by position: SVG text by id,
  `/root/children/[name=g][@inkscape:label=Layer 1]/children/[name=text][@id=headline]/children/[name=tspan]/children/0`,
  or an ODF paragraph by style,
  `/entries/[name=content.xml]/view/root/children/[name=office:body]/children/[name=office:text]/children/[name=text:p][@text:style-name=Title]/children/0`.
  A selector must match exactly one element, so give the target a unique id
  or style in the seed. The draft's pointers already do this: a name-like
  attribute such as Scribus's `ANNAME` before a coordinate, and two
  attributes together where one is not enough, as a spreadsheet cell's
  `[@Col=3][@Row=2]`. Only an element's text is read by position, as
  `children/0`.
- When an app may split an element's text into runs, check it whole:
  `text_equals` (or `text_contains` for a value inside a sentence) on the
  element compares all its text, however it is split. Add
  `normalize_whitespace: true` when the app may reflow spaces. Example, an
  AbiWord paragraph by its stable id:
  `{"kind": "text_contains", "file": "Documents/memo.abw", "pointer": "/root/children/[name=section]/children/[name=p][@xid=6]", "value": "at 3:30 PM"}`.
  Point a text check at the paragraph or another element the edit keeps,
  never at a run such as AbiWord's `[name=c]`: a reopened document splits
  the text into several runs. The draft lists only what changed; an
  unchanged element is in `draft.guards` when it is a like sibling of a
  changed one, and otherwise use the app's usual numbering, such as another
  paragraph's `xid`, and let the export confirm it.
- In an ODS spreadsheet no attribute names a row: the draft names it by its
  label cell, `[name=table:table-row][>table:table-cell=February]`. Where no
  cell names it alone, name the sheet in the seed, and check its whole
  text: `text_equals` on
  `/entries/[name=content.xml]/view/root/children/[name=office:body]/children/[name=office:spreadsheet]/children/[name=table:table][@table:name=Q1 Sales]`,
  or a stretch of it with `text_contains`. Cell texts join with nothing
  between, so a row reads `February23100`.
- For a line added to free text, such as an item on a note's list, the
  draft compares the whole text with `text_equals`. This rejects longer or
  negated items, but can reject a correct edit with different ordering or
  spacing. Report that limitation when the task permits such variations.
- For a note placed by its own `x` and `y`, such as Xournal++'s `<text>`
  on a layer, the draft checks its text on the layer with `text_contains`,
  which passes wherever the user puts it, and guards each note it kept.
- Some apps keep text in an attribute, one element per run, such as
  Scribus's `<ITEXT CH=...>`: add `"text_attribute": "CH"` to `text_equals`
  or `text_contains` on the frame,
  `/root/children/[name=DOCUMENT]/children/[name=PAGEOBJECT][@ANNAME=Headline]`,
  to read its runs' values joined.
- When the draft shows no values or no checks, a scratch export can expose
  `envs/<env>/seed/` only after the task has at least one valid check: it must
  pass on the captured end state and fail on the seed. Before the first
  successful export, use `act_on_build_computer` to open the saved file in an
  available GUI text editor or viewer and inspect its actual representation
  without changing it. Use the visible saved content and the task's edit to
  write a check; an export refusal can also name the end state's value, such
  as `is "44", not "1"`. If the file cannot be inspected or expressed by a
  supported check, report the limitation instead of guessing a check.
- Where easy, add one check that the rest is untouched, such as another
  text's value the edit must leave alone. `draft.guards` offers them at
  their seed values, which the end holds too: a field on the nearest like
  siblings, one the user sets, such as Planner's `work`, before a default
  they all share; the text an addition kept; a text file's lines beside its
  new one. Copy one or two into `checks`; they pass on the seed, which is
  fine, since the export needs only one check to fail there.
- The draft suggests a decimal the app writes as text, such as `146.83`,
  as a number with `tolerance: 0.001`; keep the tolerance for any number
  you check that way.
- When the draft shows an XML document's changes as `lines`, REA read it
  as text, for example because its DOCTYPE declares entities. Selectors are
  impossible there, and `line_count` with `contains` only approximates a
  value: `3:30` also matches `13:30`. Bound it with neighbouring text and
  name the check as approximate in the report's limitations.
- Some apps save a document reloaded from disk differently from one typed
  in the same session: AbiWord wraps each new insertion in its own markup.
  Your build's end state hides this, which is why whole-text checks matter;
  expect the witness to show the real format.

The kinds and pointer rules are in
[the desktop tasks section](environments.md#pick-the-checks).

### Read a binary file with a reader

When the draft notes `unreadable_view` on a binary document, add a reader to
the task: the app's own headless command, which REA runs in the computer on a
private copy of the file, and whose output a check reads instead of the file.
Write it in the app's scripting mode, print each fact on a line starting
with `REA ` (with the space), and name the copy `{file}`:

- GIMP `.xcf`, layer names, as `lines`:

  ```json
  {
    "id": "layers",
    "file": "Documents/poster.xcf",
    "argv": ["gimp-console-2.10", "-i", "-d", "-f", "-b", "-"],
    "stdin": "(let ((image (car (gimp-file-load RUN-NONINTERACTIVE \"{file}\" \"{file}\")))) (for-each (lambda (layer) (display \"\\nREA layer \") (display (car (gimp-item-get-name layer)))) (vector->list (cadr (gimp-image-get-layers image)))) (newline))\n(gimp-quit 0)\n",
    "output": "lines"
  }
  ```

  checked with `{"kind": "lines_present", "file": "Documents/poster.xcf", "reader": "layers", "lines": ["layer Summer Sale"]}`.
  Script-Fu's prompt `ts> ` starts a line, so print a newline before each
  marked line, as `\nREA` does. A text layer's text is
  `(car (gimp-text-layer-get-text layer))`.

- Blender `.blend`, objects with their type and location, as `json`:

  ```json
  {
    "id": "objects",
    "file": "Documents/scene.blend",
    "argv": [
      "blender",
      "-b",
      "--factory-startup",
      "{file}",
      "--python-expr",
      "import bpy, json; print('REA ' + json.dumps({o.name: {'type': o.type, 'location': [round(v, 4) for v in o.location]} for o in bpy.data.objects}, sort_keys=True))"
    ],
    "output": "json"
  }
  ```

  checked with `{"kind": "value_equals", "file": "Documents/scene.blend", "reader": "objects", "pointer": "/Crate/location/0", "value": 2, "tolerance": 0.001}`.
  Print every value a check compares as a number or string a check can
  name, rounded where the app stores floats.
  Blender 4 shows its Quick Setup splash at every launch until its
  preferences are saved: with `.config/blender` in `state_paths`, confirm
  Quick Setup with Continue, save the preferences (Edit → Preferences, then
  Save Preferences in the menu at its bottom left), and read a probe
  checkpoint's `changed_files` for `.config/blender/4.0/config/userpref.blend`
  before `seed`, so solves start on the scene. Blender often takes the first click on a
  menu or a dialog's button only to focus it: click again.

- A format LibreOffice opens but REA cannot read, such as a legacy `.xls`,
  converted with `--convert-to`:

  ```json
  {
    "id": "cells",
    "file": "Documents/budget.xls",
    "argv": [
      "sh",
      "-c",
      "soffice --headless --convert-to csv --outdir out \"$1\" >/dev/null && sed 's/^/REA /' out/*.csv",
      "sh",
      "{file}"
    ],
    "output": "lines",
    "timeout_s": 120
  }
  ```

  Pass `{file}` to `sh -c` as an argument, as here, rather than inside the
  script.

The reader runs without the display, in a fresh home with the app's default
settings, so use the app's headless or batch mode; set `display: true` only
for an app that has none. It must exit 0 within `timeout_s` (60 s by
default, at most 300) and print at most 1 MiB. Pick facts the change sets and
the near miss gets wrong, such as a name or a number, not the app's whole
output.

Give the task the reader in `readers`, and each check through it `reader`
and the reader's `file`. `json` readers serve `value_equals`, `value_absent`
and `member_count`; `lines` readers `lines_present`, `lines_absent` and
`line_count`. The export runs the reader in the build computer on the seed
and the end: when a check through it fails on the end, the refusal shows
what the reader printed, and a reader that fails shows its error and the end
of its stderr. Fix the reader or the check from that and export again.

### Judge the screen

Only when no file shows the change, as when the draft notes `no_change`
because the app keeps its state on screen, write the task's checks as
screen judges: `{"id": "shown", "kind": "screen_judge", "question": "Does the
calculator's display show 8.568?"}`. A model, the judge, answers the question
on a screenshot three times, and the check passes when most answers are yes.

- REA keeps a screenshot at each checkpoint. Mark `seed` with the screen
  showing the state before the task, where the answer is no, and `end` with
  the change showing, where it is yes: the bundle ships both as the judge's
  examples.
- Ask about what the change makes visible, with exact values, so the near
  miss is a no: a result, a label, a selected item. Avoid what a window
  moved or a cursor blinking can change.
- The prompt asks to leave the result showing, since the judge sees only
  the screen when the agent stops.
- A task with screen judges holds only screen judges and no readers. The
  export refuses one when a file shows the change, and checks none of its
  questions: the witness does, running the bundle's own judge with the
  runner's model endpoint (`LITELLM_BASE_URL` and `LITELLM_API_KEY`, or
  `[model]` in `.agentenv/config.toml`) on a fresh screenshot at each stage.
  Without an endpoint the witness's check fails: say what to set and stop.
- The judge's model is `[model.roles] judge`, else `[model] default`, else
  `anthropic/claude-sonnet-5-5`. `agent-env run --judge-model` does not
  reach it. Each grade costs about $0.02.
