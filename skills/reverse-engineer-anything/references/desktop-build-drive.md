# Desktop build — drive the app

Read this part when operating the app on the build computer. The [index](desktop-build.md) lists all stages.

## Drive the app

- Pass `computer_id` and the action's fields at the top level: click
  `{x, y, count}`, scroll `{x, y, direction, amount}`, a screenshot region
  `[x0, y0, x1, y1]`. The rest are in
  [the build-computer guide](https://github.com/morluto/rea/blob/main/docs/desktop-build-computer.md).
- Take a `screenshot` before pointing: points are pixels of the latest
  frame. If a response is too large, ask for a `region`, or `jpeg` with a
  lower `quality`. A screenshot with `region` does not capture the screen
  again; it crops the latest frame, so take a full screenshot, or a `wait`
  with `screenshot: true`, first. The crop then becomes the latest frame:
  take a full screenshot before pointing again.
- A drawn caret does not prove keyboard focus. After using a toolbar
  control, click into the document, then type a few characters and look
  before a long text.
- Confirm a dialog with `key` Return, not a trailing `\n` in `type`.
- An action's own screenshot is taken at once. After opening a menu, a
  dialog or a window, look with
  `{"action": "wait", "ms": 500, "screenshot": true}`.
- On a computer started from a request the app is not open at first, and
  `start_build_capture` opens it: never open it yourself before that. Do not
  close it while capturing; the capture ends when the app exits. When the
  app is closed at any other time, open it from Applications → Other → the
  environment's name.
- Type a secret with `{"action": "type_secret", "secret": "<handle>"}`,
  only into a field that masks what is typed: check in a screenshot that it
  is a password field, which shows dots. A screenshot shows any field that
  shows its text, such as many licence-key boxes, so never type a secret into
  one: say the app needs a secret the build cannot type unseen, and stop.
  `type_secret` takes no `screenshot`; look with a `wait` after it. A refusal
  names the secret's file and what is wrong with it: tell the person, never
  the value.
- Prefer shortcuts and typing to long pointer paths: `key` takes `keys`, an
  array holding one chord's keys, such as
  `{"action": "key", "keys": ["Control", "s"]}`, and `type` turns `\n` into
  Enter.
- Before `type`, check in a screenshot that a text cursor or a focused
  field is there. In apps with single-key shortcuts, such as Inkscape, text
  typed without one runs as commands.
- Save As differs by app. Check the dialog's current folder first: most
  open in the home, so click Documents in the sidebar, but Scribus opens in
  `~/Documents` and its sidebar has no Documents entry. Type only the file
  name. A dialog taller than the 1280×800 screen hides its buttons:
  maximize it from its title bar, or confirm it with `key` Return, as when
  HomeBank's Save button is off-screen. When a GTK Save dialog ignores
  clicks or runs off the screen, type `~/Documents/<name>` in its Name field
  and press Return.
- Answer the app's save questions, such as keeping the format, then check
  the saved path in the title or status bar, or the dialog's folder when
  the app shows only the name, and that it shows no unsaved mark, before
  you mark a checkpoint or check. Where the title never shows one, as in
  HomeBank, a greyed Save or Revert, or the file reopened from recent
  files, confirms the save.
- Qt spin boxes change their value on scroll: move the pointer off them
  before you scroll.
- gLabels edits an object's text in Object properties → Text, not on the
  canvas.
- In Grisbi's transaction form Return moves to the next field; only Return
  in the last field, Notes, records the transaction.
- ghostwriter autosaves a new document as `~/Documents/untitled-1.md`: name
  it with File → Rename, not Save As; Ctrl+Shift+S does nothing, and Enter
  after a checklist item starts another `- [ ]` item.
- KMyMoney's first launch opens the New File Setup wizard; Finish asks for a
  storage type (XML), then a Save As where typing `Documents/<name>.kmy`
  works. Its date field is a sectioned Qt editor: double-click the month and
  type each part, since Ctrl+A garbles it. A new transaction's payee comes
  prefilled and selected. Amounts are saved as reduced fractions, such as
  `-1749/20`, so compare them exactly. Untick Help → Tip of the Day → "Show
  tips on startup" before `seed`, or the tip appears at every boot.
- QElectroTech: an element dropped from Collections follows the pointer until
  a click on the folio places it. Its title shows only the app, so it needs
  `state_paths`; its settings are in `~/.qet`.
- Rosegarden: after a dialog its Transport window can take keyboard focus,
  so save with File → Save.
- Pencil2D: the Tools dock is too narrow for its buttons, so use shortcuts
  (B for the brush); double-click a layer's name to rename it.
- Umbrello: the title shows no unsaved mark, so confirm a save with a probe
  checkpoint. An Untitled document autosaves `~/autosave.xmi`: delete it
  before `seed`. Add attributes from the tree: right-click the class → New →
  Attribute.
- Hydrogen: the computer has no audio device, so Hydrogen falls back to a
  null driver and its BPM field snaps back to 120 within about 100 ms.
  Before `seed`, set Preferences → Audio System → ALSA with device `null`
  and click "Apply and restart output", which `~/.hydrogen/hydrogen.conf`
  keeps for the seed; also set autosaves per hour to 0, and dismiss the
  development-version dialog with "Don't show again". `pulseaudio` as an
  extra package does not help.
- Poedit cannot add entries by hand. Use File → New, pick the language and
  save to `Documents` first (Sources Paths stays locked until then), then
  Properties → Sources Paths → + → Add Files with a source such as
  `/usr/lib/python3.12/argparse.py`. It writes `fr.mo` beside the `.po`, and
  the language box's autocomplete popup takes the first OK click.
- CherryTree: its first-run autosave "Choose Storage Type" dialog swallows
  keys, so save once early as `.ctd` and untick autosave.
- VSCodium (its tarball, with `extra_packages: ["libnss3",
  "libasound2t64"]`) runs on outside REA's reach, so `stop_build_capture`
  fails to clean it up: after `end`, quit it with Ctrl+Q, then stop. Enter
  accepts its word suggestions, so press Escape after typing a line.
- Glade: a new widget's id is empty until you set it, and a second save
  writes a `.glade~` backup, which shows in the draft as an unrelated
  change. A backup present at `seed` is seeded with the document, so trash
  it before `seed`. The draft names a button's `<child>` by the id
  its widget carries, `[name=child][>object@id=submit_button]`, which moving
  the button keeps; give the widget an id before `seed` so it can.
- VYM: the title never names the map, so pass `Documents/<map>.vym` in
  `state_paths`. Its settings live in `.config/InSilmaril` and are written
  only at a clean exit. It writes `<map>.vym.lock` while a map is open, so
  close the map before `seed`. Press A only after clicking a branch on the
  canvas: keys typed in the tree editor run other shortcuts.
- KmPlot: Create → Cartesian Plot, then edit the formula in the Function
  tab and press Return. It stores minus as U+2212 (`−`). Its file:// title
  still names the file.
- RedNotebook keeps each month in `~/.rednotebook/data/YYYY-MM.txt`, YAML
  read as text, folded at about column 80: pick check phrases the fold keeps
  on one line.
- Qt5 apps saving with QDom, such as KmPlot, write attributes in a random
  order in each process, so check their XML by element, never by whole line.
- Gnumeric's desktop entry is `org.gnumeric.gnumeric`. Its Save As dialog
  runs off the 1280×800 screen: type `~/Documents/<name>` in Name and press
  Return. Rename a sheet with right-click on its tab, then Rename….
- Parley's title shows the collection's title, so name the file in
  `state_paths`. File → New opens the new collection's Properties dialog:
  confirm it with OK, since Cancel keeps the old collection and its autosave
  lock open. A new collection starts with 15 blank entries: delete them.
  Pick languages from the dropdown; a typed name keeps the previous locale.
  While a document is open KDE keeps an autosave and its `.lock` in
  `~/.local/share/stalefiles/parley/`, and there is no File → Close: before
  `seed`, use File → New, then reopen the collection from Open Recent.
- Sigil: pass `extra_packages: ["libqt5svg5"]`, or its SVG toolbar icons are
  blank. Its title names the book, so it needs no `state_paths`. It unpacks
  the open book into `.local/share/sigil-ebook/sigil/workspace/Sigil-XXXXXX/`
  and deletes it on exit, so never name the whole `sigil-ebook` folder: that
  seeds the stale copy.
- What the app saved under the home before `seed`, such as a document in
  `~/Documents` or its settings, is part of the seed. A file you move to the
  Trash is left out, and the export lists it in `limitations`. Trash a stray
  file rather than starting over. JabRef 3.8 writes `<file>.bak` and
  `<file>.sav` beside a `.bib` it saves; in the owned folder they are seeded
  and show in the draft as noise, so trash them before `seed` if they should
  not ship.
- Dismiss first-run dialogs, such as a welcome screen, before `seed`. A
  choice the app saves only later, such as Inkscape's "show this every
  time", may not reach the seed, so expect the dialog in the witness too.
- Some apps write their settings late: Freeplane writes
  `~/.config/freeplane/1.7.x/auto.properties` only once Preferences is
  confirmed, and a seed without it reopens its documentation map. Before
  `seed`, open the app's preferences and confirm them, then read a probe
  checkpoint's `changed_files` to see the settings file written.
- Before `seed`, click into the document to clear any selection the app
  would save: Gnote saves its cursor and selection with the note.
- An app whose state folder is named after it, such as
  `~/.local/share/gnote`, or after it and its version, such as TreeLine's
  `~/.treeline-3.1`, is found without `state_paths`.
- TreeLine: File → New opens a template window. Book List's CATEGORY makes
  AUTHOR children by default; change it under Data → Configure Data Types →
  Default Child Type. A new child opens an inline rename showing "", so
  press Escape and fill its fields in the Data Edit tab. Ctrl+A adds a child
  node even while a field has focus. Clicking a node already selected starts
  an inline rename, so Ctrl+X then cuts its text: cut a node from its
  context menu. It saves nodes sorted by their
  generated uid1, so their order changes from run to run. The draft names a
  new node by its format and a field of its `data`,
  `/nodes/[format=BOOK][>data~1Title=The Silk Roads]`, and checks its other
  fields through that, so give each new node a title no other node has.
- After an app crashes, capture again on a fresh computer, so the seed
  carries no crash-recovery state, such as MyPaint's "Recover interrupted
  work?".
- Give what the task changes a stable name where the app has one, such as an
  id in Inkscape's Object Properties, so a check can select it.
- Expect apps to split text into runs: Writer's revision ids split an
  edited paragraph into spans and may give it an automatic style such as
  `P1`, and AbiWord wraps each insertion in `<c>`. Check such text whole
  with `text_equals` (see [Write the task](desktop-build-task.md#write-the-task)), and find the paragraph by
  something the edit keeps, such as AbiWord's `xid`.
- Freeplane's first launch opens a documentation map: close it with Ctrl+W.
  Its Ctrl+N asks for a template.
- MyPaint 2.0.1 crashes on brush strokes on the build computer: build its
  seed with flood fill and layer operations.
- GnuCash's Ctrl+S on a new book opens a Save dialog with no format choice:
  use File > Save As to pick XML. Close the book (File > New File) before
  `seed`, so its `.LCK` lock is not seeded.
