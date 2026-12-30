# Desktop app environments from a request

Read this part first for upfront questions, blockers, and sign-in/licence state. The [index](desktop-build.md) lists all stages.

Use this when someone asks for an environment of a Linux desktop app with a
task, such as "Build me an Inkscape environment where the agent changes a
poster's headline and saves it". You are the building agent: you drive the
app on a build computer through REA's MCP tools, write the task, export the
bundle and witness it in a fresh computer. REA runs no model. The tools are
MCP-only and need a Linux host with Docker, agentenv and REA's packed
runtime. When a start reports one missing, tell the person to run
`rea doctor --provider desktop_build` and apply its fixes, or
`rea setup --client <client> --desktop-build` and restart the client, and
stop.

For the whole build:

- Drive the app only with `act_on_build_computer`. Never script it, run
  commands in the computer or write its files another way. The one command
  you write for the computer is a task's reader, which REA runs to check a
  file; it never makes the seed or the edit.
- Ask the upfront questions once, then work on your own. Pause only when
  blocked.
- The seed's content is synthetic. Never put real personal data in it.
- Close every computer you start, on success and on failure.
- Note the time you start; the report gives the build time.

## Ask once, upfront

In one message, ask only what the request leaves open, and keep the list for
the report. Skip each question the request answers; when it answers them all,
start without asking:

1. The app and the task, if either is unclear: what changes, in which
   document.
2. Whether they have a starting file of their own; otherwise you make one.
3. Whether they want the tasks measured after the witness: with which
   model, within which budget, and whether to harden a task until it lands
   in the band.
4. If so, whether they want to review the tasks before those solves.

When you cannot ask, as in a headless `claude -p` run, do not stop: take
these defaults for whatever the request leaves open, say which you took in
your first message and in the report, and go on. Install from the Ubuntu
archive, make a synthetic seed, skip the review, and measure each task
within $4 in all, with the model the request names, without hardening.

## When you are blocked

Stop, say what you need and wait only for:

- a licence the app or its installer asks someone to accept: never accept it
  on your own; name it and where to read it, and go on only once the person
  says they accept it. Then record their words with `record_build_consent`,
  kind `licence`, and accept it on their behalf;
- credentials: ask the person to write each secret, and nothing else, in a
  file named after a handle you choose, such as `keepassxc-master`, in
  `~/.config/rea/build-secrets/` on this host (under `$XDG_CONFIG_HOME` when
  it is set), readable only by them (`chmod 600`), and wait until they say it
  is there; then type it with `type_secret` (see [Drive the app](desktop-build-drive.md)). Never ask
  for a password or key in chat, and never read, list or print that folder;
- a signed-in state in the seed: by default the export withholds it (see [Sign-in and licence state](#sign-in-and-licence-state)). Seed it only when the person says the bundle
  may hold it: record their words with `record_build_consent`, kind
  `seed_sign_in`, and export with `seed_sign_in: true`;
- an install this flow cannot do (see [Choose the install](desktop-build-install.md)).

Decide everything else yourself and note it in the report.

## Sign-in and licence state

What an app writes when someone signs in or activates a licence is withheld
from the seed: the bundle's receiver supplies their own. Mark
`pre-sign-in` with `mark_build_checkpoint` just before the sign-in or
activation and `post-sign-in` just after, both before `seed`: every file
under the owned paths that changed between them is withheld, and the draft
leaves it out. A file the app writes at first launch, such as a trial's
licence file, changes before you can mark anything: name it in
`export_build_environment`'s `withhold`. The export lists each withheld file
in `withheld_files` with the environment variable a deploy reads it from and
the handle of the secret REA keeps its bytes in; a check may not name one.
The export refuses a seed file holding a withheld file's exact bytes, such as
a `.bak` copy, but a backup that differs from it is not caught: trash backups
before `seed`.
Explicitly withhold any other files the person identifies as sensitive;
REA does not infer secrecy from a value's shape or a file name.
