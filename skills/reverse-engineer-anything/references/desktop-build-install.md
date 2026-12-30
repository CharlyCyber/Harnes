# Desktop build — install

Read this part when choosing the Ubuntu archive, repository, package, AppImage, or tarball. The [index](desktop-build.md) lists all stages.

## Choose the install

The computer is Ubuntu 24.04 (noble) on this host's architecture only. Use
the first source that has the app:

| Source                       | `install`                                                                                   |
| ---------------------------- | ------------------------------------------------------------------------------------------- |
| Ubuntu archive               | `{"kind": "archive", "package": "inkscape"}`                                                |
| PPA or vendor apt repository | `{"kind": "apt_repository", "package", "uri", "suite", "components", "key_file"}`           |
| `.deb` by URL                | `{"kind": "package_file", "url", "sha256", "architecture", "dependencies"}`                 |
| AppImage by URL              | `{"kind": "appimage", "url", "sha256", "architecture", "extra_packages"}`                   |
| Tarball by URL               | `{"kind": "tarball", "url", "sha256", "architecture", "program", "name", "extra_packages"}` |

- A PPA's `uri` is `https://ppa.launchpadcontent.net/OWNER/NAME/ubuntu`,
  `suite` `noble`, `components` `["main"]`. `key_file` is the repository's
  signing key saved on this host; for a PPA, fetch it from
  keyserver.ubuntu.com by the fingerprint its Launchpad page shows.
- When the app exits at launch for want of a runtime piece its package does
  not install, start a new build computer with that package in
  `extra_packages`, up to 16 archive names; the export installs them too.
  MyPaint needs
  `{"kind": "archive", "package": "mypaint", "extra_packages": ["librsvg2-common"]}`
  for its SVG icons, and Freeplane `["openjdk-17-jre"]`, since its launcher
  refuses noble's Java 21. Name one up front, too, when a package the app
  only recommends holds its content, such as QElectroTech's element library
  `qelectrotech-data`, without which no component can be placed.
- Take the `.deb` path only when the app is not in the archive at all, not
  to add a package. Ask the requester for its URL and SHA-256; do not fetch
  a vendor's download page yourself. List its `Depends` as `dependencies`,
  with any runtime piece it lacks: it installs with the network off.
- Take an AppImage or a tarball only when no package has the app. Pin it by
  the release file's URL for this host's architecture and the SHA-256 its
  project publishes, such as a GitHub release asset's digest or the
  release's `SHA256SUMS`; ask the requester when the project publishes none.
  The computer downloads it when the bundle is put, refuses other bytes, and
  unpacks it under `/opt/rea-apps/<desktop_entry>` with the network off; the
  export downloads the same file.
- An AppImage installs its own desktop entry, so `desktop_entry` is the
  `.desktop` file at the top of the image, such as FreeCAD's
  `org.freecad.FreeCAD`. A wrong name fails the start with the entries the
  image has: start again with one of them. The image brings its libraries,
  so `extra_packages` is rarely needed; FreeCAD 1.1.4's needs none.
- A tarball has no entry of its own. `program` is the program's path inside
  the archive, such as `firefox/firefox`; REA writes an entry named
  `desktop_entry` that runs it with the files it opens, and `name` is what
  the Applications menu shows. A tarball uses the computer's libraries: name
  what its program lacks in `extra_packages`. gzip, bzip2 and xz archives
  are read, zstd ones are not.
- Flatpak and snaps are not supported: say so and stop. Flatpak's sandbox
  needs user namespaces the computer's container does not grant, so a
  Flathub app installs but never opens; ask for the project's AppImage,
  tarball or `.deb` when it ships one. An archive package that only installs
  a snap, such as noble's `firefox`, counts as a snap. A package with no
  build for this host's architecture (some PPAs are amd64 only) cannot be
  installed either.
- `desktop_entry` is the package's `.desktop` file name under
  `/usr/share/applications` without `.desktop`, such as
  `org.inkscape.Inkscape`. Add `window_class` when you know it; Inkscape's
  is `Inkscape`. AbiWord's entry is `abiword` and its class `Abiword`.
- To find the entry, read the package's file list: its page on
  packages.ubuntu.com, or `apt-get download PKG && dpkg -c PKG_*.deb` where
  apt runs. The entry may ship in a companion `-data` or `-common` package,
  as Planner's in `planner-data`: read that package's list too. The entry's `StartupWMClass` may not be the window's real
  class, so do not take `window_class` from it: MuseScore 3's says
  `mscore3`, its window's is `MuseScore3`. The export uses the class the
  capture saw.
