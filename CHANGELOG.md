# Changelog

## 5.2.8 — 2026-12-03

### Fixed

- Fresh Termux installs no longer get stuck before the tool even
  starts: when no mirror is selected yet and the randomly picked
  mirror is still syncing (`pkg update` fails with a file-size/hash
  mismatch), the README bootstrap/single command now switches the
  main repository to the official Termux mirrors
  (`packages.termux.dev`, then `packages-cf.termux.dev`) and retries.
- The tool itself now does the same automatic mirror recovery
  whenever refreshing the package list fails on Termux, restoring
  the original `sources.list` if the official mirrors also fail.

## 5.2.7 — 2026-12-02

### Changed

- Replaced the old `XD Tools.jpg` header image with a new updated
  banner (`assets/banner.svg`) matching the current tool: terminal
  menu preview, gradient tool name, author credit, and
  Since 2023 / version / Termux-Linux chips. The old image file
  was removed from the repository.

## 5.2.6 — 2026-12-02

### Changed

- README redesigned to be more stylish: centred header with logo,
  badge rows, feature/profile/platform tables, menu preview,
  history timeline (running since 2023), and an author card.

## 5.2.5 — 2026-12-02

### Added

- README badge row at the top (Since 2023, License, Version,
  Python, Platform, Package Managers) and a "Running since 2023"
  note in both the README and the LICENSE, showing the tool was
  first released in 2023.

## 5.2.4 — 2026-12-02

### Changed

- License clarified: giving author credit does not transfer
  ownership, and nobody may make an identical or substantially
  identical clone/remake of this tool — including its code, name,
  banner, menu, profile structure, or overall presentation —
  whether by copying the code or rewriting it to imitate the tool.
  Permitted reuse must be part of a genuinely different project.

## 5.2.3 — 2026-12-02

### Changed

- License now states the mandatory author-credit rule explicitly:
  anyone who copies this code or uses it in their own project must
  give clear and prominent credit to XD Jibon Mahmud
  (XD4RK-W4RR10R) with a link to the original repository, in their
  README/documentation, about/credits screen, and every source file
  containing copied or derived code. Without that credit, the
  permission to copy or reuse the code does not apply.

## 5.2.2 — 2026-12-02

### Changed

- License changed from Apache License 2.0 to a strict proprietary
  **All Rights Reserved** license for version 5.2.2 and later.
  Personal, non-commercial use of an unmodified copy is permitted;
  copying, modifying, redistributing, publishing, selling, or
  commercial use requires prior written permission from the
  copyright holder. Earlier versions remain under the license that
  accompanied them.

## 5.2.1 — 2026-12-02

### Fixed

- Sub-menu buttons are now neatly stacked one per line with
  colour-coded keys, instead of one long line that wrapped
  messily on mobile screens.

## 5.2.0 — 2026-12-02

### Added

- **Back button** on every sub-menu: after opening List, a profile
  screen, or finishing an install, `[B] Back to main menu` returns
  to the main menu (on a fresh page) instead of leaving the tool.
  `[0] Exit` is unchanged.

## 5.1.0 — 2026-12-02

### Changed

- The tool now opens on a fresh page: the terminal (including
  scrollback) is cleared before the banner, so the git clone /
  package install output above it is no longer shown. Use
  `--no-clear` to keep the previous output.

## 5.0.0 — 2026-12-02

### Added

- **Linux support.** The tool is no longer Termux-only: it
  auto-detects Termux or a Linux package manager — apt
  (Debian/Ubuntu/Kali), dnf (Fedora/RHEL), pacman (Arch/Manjaro),
  zypper (openSUSE) or apk (Alpine) — translates package names per
  platform (e.g. `python` → `python3`, `7zip` → `p7zip-full`,
  `fd` → `fd-find`, `golang` → `go`), skips Termux-only packages
  (`termux-tools`, `termux-api`, `proot-distro`) on Linux, and uses
  `sudo` on Linux when not running as root.
- Verified on Ubuntu 24.04: all 79 mapped `full`-profile packages
  exist in the apt repositories, and a real install run
  (`--profile fun`) installed and reported correctly.

## 4.6.0 — 2026-12-02

### Changed

- Banner heading: the big username at the top right is replaced by
  the tool name itself, `TERMUX-BASIC PACKAGE-SETUP`, in spaced
  gradient letters.

## 4.5.0 — 2026-12-02

### Changed

- Bio removed from the banner.
- Banner is now compact for mobile displays: profile photo on one
  side, info on the other side, 60 columns wide and much shorter.
  It shows first when the tool runs, with the menu / install
  process below it.
- Profile runs show a short summary instead of the full package
  catalogue (use `--list` for every package name), and a
  successful install ends with next-step commands.

## 4.4.0 — 2026-12-02

### Changed

- Banner redesigned: the author's **GitHub profile photo** is now
  rendered as colour half-block terminal pixels inside a rainbow
  gradient box, with the spaced `XD4RK-W4RR10R` username, the tool
  version at the side, and the author details below.
- Removed the last two author-detail lines (GitHub stats and
  joined date) as requested.

## 4.3.1 — 2026-12-02

### Changed

- Banner is now fully **colorized**: a 256-colour rainbow gradient
  across the `XD4RK-W4RR10R` ASCII art, borders and title, with
  coloured author-detail labels and values. Colours turn off
  automatically when output is not a terminal or `NO_COLOR` is set.

## 4.3.0 — 2026-12-02

### Added

- Stylish ASCII banner with the author's GitHub username
  `XD4RK-W4RR10R`, the tool version in small text at the side, and
  the author's full GitHub profile details below the banner
  (name, company, website, GitHub, Twitter, location, hireable,
  bio, public repos/followers/following, joined date).

## 4.2.0 — 2026-12-02

Basic and advanced coverage audit: the basic/standard profiles were
already complete for everyday use, but several advanced tools were
missing. All package names below were verified against the current
Termux main repository.

### Added

- New `advanced` profile and `devtools` category: neovim, zsh, gh (GitHub CLI),
  ripgrep, fd, fzf, bat, eza, rsync, ncdu, build-essential, gdb,
  binutils, ninja, autoconf, automake, libtool, rust, lua54, kotlin,
  gradle, android-tools, ffmpeg, imagemagick
- New `database` category: libsqlite (SQLite), mariadb, postgresql,
  redis (included in `full`, or install with `--profile database`)
- `less` added to core; `socat` and `netcat-openbsd` added to network

## 4.1.0 — 2026-12-02

### Added

- The script now runs on **every Python version** available in Termux:
  Python 2.7 and all Python 3.x releases. Start it with `python`,
  `python2` or `python3` — whichever is installed.
- `--with-python2` option to also install Python 2.7 for old tools
  (end-of-life, so it is never installed by default).
- `python-pip` added to the languages profile.

### Changed

- Everything follows the latest Termux repository versions (checked
  2026-12-02): Python 3.14.10, Node.js 26 (`nodejs`, replacing
  `nodejs-lts`), OpenJDK 25 (`openjdk-25`, replacing `openjdk-21`),
  Go 1.27, Ruby 4.0, PHP 8.5. Package names stay unpinned, so future
  repository updates are picked up automatically.

## 4.0.0 — 2026-12-02

A modern rewrite of the original 2023 tool.

### Added

- Install profiles: `basic`, `standard` (recommended), `full`, and
  single categories (`core`, `languages`, `network`, `utilities`, `fun`)
- Interactive menu plus command-line options:
  `--profile`, `--list`, `--dry-run`, `--yes`, `--no-upgrade`,
  `--storage`, `--version`
- New packages: nodejs-lts, 7zip, gnupg, jq, tree, file, termux-tools,
  make, cmake, pkg-config, net-tools, iproute2, whois, proot-distro,
  termux-api, tmux, htop, bc, toilet, cmatrix
- Already-installed packages are detected and skipped
- Unavailable or failed packages are reported in a summary instead of
  aborting the whole setup; batch install falls back to one-by-one
- Optional shared-storage setup (`termux-setup-storage`)

### Changed

- Uses `pkg` (recommended by Termux) instead of calling `apt` directly
- `java` → `openjdk-21`, `unrar` → `7zip`, `host` → covered by `dnsutils`
- Main script renamed from `XD-Setup-Enc.py` to `XD-Setup.py`
- README rewritten with profiles, usage and package tables

### Removed

- Obfuscated script — the source is now plain, readable Python
- End-of-life `python2`, and `python-dev` / `python3`
  (`python` is Python 3 and provides `python3`)
- `macchanger` (not in the Termux main repository; needs root)
- Duplicate entries (`ruby` and `hydra` were listed twice)

## 3.0 — 2023-06-05

- Original release: fixed list of ~39 basic packages installed with
  `apt`, shipped as the obfuscated `XD-Setup-Enc.py`.
