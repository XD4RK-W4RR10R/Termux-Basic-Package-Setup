# Termux Basic Package Setup

![Since 2023](https://img.shields.io/badge/Since-2023-brightgreen)
![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-red)
![Version](https://img.shields.io/badge/Version-5.2.5-blue)
![Python](https://img.shields.io/badge/Python-2.7%20%7C%203.x-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-black)
![Package Managers](https://img.shields.io/badge/Package%20Managers-pkg%20%7C%20apt%20%7C%20dnf%20%7C%20pacman%20%7C%20zypper%20%7C%20apk-purple)

<img src="XD%20Tools.jpg" width="175" align="right" alt="XD Tools">

**All-in-one basic package setup for Termux and Linux.**

New Termux and Linux users usually have to install dozens of packages
one by one before they can start programming or learning. This tool
does that setup in one run, grouped into profiles so you only install
what you need. It auto-detects your platform — Termux, or Linux with
apt / dnf / pacman / zypper / apk — and translates package names
automatically (for example `python` → `python3` on Debian/Ubuntu,
`golang` → `go` on Arch). Termux-only packages are skipped on Linux.

Created by **XD Jibon Mahmud** ([XD4RK-W4RR10R](https://github.com/XD4RK-W4RR10R)).

**Running since 2023** — first released in 2023 and continuously
maintained and upgraded since then.

## Features

- **Termux + Linux** — auto-detects Termux or your Linux package
  manager (apt, dnf, pacman, zypper, apk), translates package names,
  and uses `sudo` on Linux when needed
- **Profiles** — `basic`, `standard` (recommended), `advanced` and
  `full`, plus single categories such as `network` or `database`
- **Modern package names** — updated for the current Termux repository
  (`openjdk-25` instead of the old `java`, `7zip` instead of `unrar`,
  no end-of-life Python 2, no duplicate packages)
- **Safe to re-run** — already-installed packages are skipped
- **Resilient** — a package that is unavailable or fails to install is
  reported at the end and does not block the rest of the setup
- **Latest versions** — package names are not pinned, so `pkg` always
  installs the newest release in the Termux repository (checked
  2026-12-02: Python 3.14.10, Node.js 26, OpenJDK 25, Go 1.27,
  Ruby 4.0, PHP 8.5)
- **Runs on every Python** — the script itself works with Python 2.7
  and all Python 3.x versions, so `python`, `python2` or `python3`
  can all start it
- **Readable source** — plain Python, no obfuscation; read it before you
  run it
- **Dry-run mode** — preview exactly what would happen first
- **Fresh-page start** — the screen is cleared when the tool
  starts, so the banner opens on a clean page with nothing above
  it (`--no-clear` keeps the old output)
- **Compact mobile banner** — shown first when the tool runs: the
  author's GitHub profile photo as colour terminal pixels on one
  side, the tool name, version and profile info on the other side,
  in a
  60-column gradient box; the menu / install process follows below

## Requirements

- Termux (from [F-Droid](https://f-droid.org/packages/com.termux/) or
  the official [Termux GitHub releases](https://github.com/termux/termux-app/releases);
  the old Play Store build is outdated) **or** a Linux distribution
  with apt, dnf, pacman, zypper or apk, plus Python 3 (or Python 2.7)
  and git
- An internet connection and enough free storage for the profile you pick
  (`advanced`/`full` are large — over 1 GB with all languages,
  databases and media tools)

## Install and run

Termux:

```bash
pkg update && pkg install git python -y
git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git
cd Termux-Basic-Package-Setup
python XD-Setup.py
```

Linux (Debian/Ubuntu example; use your distro's package manager for
the first line):

```bash
sudo apt update && sudo apt install git python3 -y
git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git
cd Termux-Basic-Package-Setup
python3 XD-Setup.py
```

`python`, `python2` and `python3` all work — use whichever Python
version you already have installed.

Then choose a profile from the menu. `Standard` is the recommended
starting point for most users. Every sub-screen has a **[B] Back**
option that returns to the main menu; **[0] Exit** leaves the tool.

### Single command

```bash
pkg install git python -y && rm -rf Termux-Basic-Package-Setup && git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git && cd Termux-Basic-Package-Setup && python XD-Setup.py
```

## Usage

```bash
python XD-Setup.py                    # interactive menu
python XD-Setup.py --profile basic    # core tools only
python XD-Setup.py --profile standard # core + programming languages
python XD-Setup.py --profile advanced # standard + dev/media/Android tools
python XD-Setup.py --profile full     # everything, incl. databases
python XD-Setup.py --profile network  # network tools only
python XD-Setup.py --list             # show packages, install nothing
python XD-Setup.py --dry-run          # preview commands, install nothing
python XD-Setup.py --profile full --yes --storage   # no prompts + storage
python XD-Setup.py --with-python2   # also install Python 2.7 (old tools)
```

| Option | Meaning |
| --- | --- |
| `-p`, `--profile NAME` | Profile or category to install |
| `-l`, `--list` | List packages and exit |
| `-n`, `--dry-run` | Show what would run, change nothing |
| `-y`, `--yes` | Do not ask for confirmation |
| `--no-upgrade` | Skip the system upgrade first |
| `--with-python2` | Also install Python 2.7 (end-of-life; old tools only) |
| `--storage` | Run `termux-setup-storage` at the end (Termux only) |
| `--no-clear` | Do not clear the screen before the banner |
| `-v`, `--version` | Show the tool version |

## What gets installed

| Category | Packages |
| --- | --- |
| **core** | bash, coreutils, curl, wget, git, nano, vim, zip, unzip, tar, 7zip, openssl, openssh, gnupg, jq, tree, file, less, termux-tools |
| **languages** | python (latest Python 3), python-pip, nodejs (latest), php, ruby, perl, golang, openjdk-25, clang, make, cmake, pkg-config |
| **network** | nmap, hydra, dnsutils, net-tools, iproute2, tor, w3m, bmon, whois, socat, netcat-openbsd |
| **devtools** | neovim, zsh, gh, ripgrep, fd, fzf, bat, eza, rsync, ncdu, build-essential, gdb, binutils, ninja, autoconf, automake, libtool, rust, lua54, kotlin, gradle, android-tools, ffmpeg, imagemagick |
| **database** | libsqlite (SQLite), mariadb, postgresql, redis |
| **utilities** | fish, proot, proot-distro, termux-api, tmux, htop, wcalc, bc |
| **fun** | figlet, cowsay, toilet, cmatrix |

Profiles: `basic` = core · `standard` = core + languages ·
`advanced` = standard + devtools + network + utilities ·
`full` = all categories.

> Note: `termux-api` also needs the Termux:API Android app to do anything.

## What changed in v4.0.0

The original 2023 release (v3.0) installed a fixed list with `apt`,
included end-of-life and renamed packages, listed some packages twice,
and shipped as an obfuscated script. v4.0.0 is a clean rewrite:

- Uses `pkg`, the package manager Termux recommends
- Updated/renamed packages, duplicates and dead packages removed
- Added Node.js, 7zip, jq, tmux, proot-distro and more
- Profiles, `--list`, `--dry-run`, install summary and error reporting
- Source is readable — the old `XD-Setup-Enc.py` is gone

See [CHANGELOG.md](CHANGELOG.md) for details.

## Responsible use

Network tools such as `nmap` and `hydra` are included for learning and
for testing systems **you own or have permission to test**. Using them
against other people's systems without permission may be illegal.

## License

**Proprietary — All Rights Reserved, with mandatory author credit.**
You may download and run this tool for personal, non-commercial use.
If you copy this code or use it in your own project, you **must**
give clear and prominent credit:

> Based on Termux-Basic-Package-Setup by XD Jibon Mahmud
> (XD4RK-W4RR10R) — https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup

The credit must appear in your README/documentation, any
about/credits screen, and every source file containing copied or
derived code. Copyright and license notices must be kept intact,
changes must be stated, and nobody may claim the original work as
their own — giving credit does not transfer ownership. Making an
identical or substantially identical clone/remake of this tool
(including its name, banner, menu, profile structure, or overall
presentation), selling it, commercial use, or republishing it as a
standalone product requires prior written permission. See
[LICENSE](LICENSE) for the full terms. This license applies to
version 5.2.5 and later; earlier versions remain under the license
that accompanied them.

Thanks for using my tool!
