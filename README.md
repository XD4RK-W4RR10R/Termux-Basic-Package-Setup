<div align="center">

<img src="assets/banner.svg" width="900" alt="Termux Basic Package Setup banner">

# ⚡ Termux Basic Package Setup

### All-in-one basic package setup for Termux and Linux

![Since 2023](https://img.shields.io/badge/Since-2023-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-All%20Rights%20Reserved-red?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-5.2.8-blue?style=for-the-badge)

![Python](https://img.shields.io/badge/Python-2.7%20%7C%203.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-black?style=for-the-badge)
![Package Managers](https://img.shields.io/badge/Package%20Managers-pkg%20%7C%20apt%20%7C%20dnf%20%7C%20pacman%20%7C%20zypper%20%7C%20apk-purple?style=for-the-badge)

**Running since 2023** · Created by **XD Jibon Mahmud**
([XD4RK-W4RR10R](https://github.com/XD4RK-W4RR10R))

[Features](#-features) · [Quick Start](#-quick-start) ·
[Profiles](#-profiles) · [Usage](#-usage) ·
[Packages](#-what-gets-installed) · [License](#-license)

</div>

---

New Termux and Linux users usually have to install dozens of packages
one by one before they can start programming or learning. This tool
does that setup in **one run**, grouped into profiles so you only
install what you need.

It auto-detects your platform — Termux, or Linux with
apt / dnf / pacman / zypper / apk — and translates package names
automatically (for example `python` → `python3` on Debian/Ubuntu,
`golang` → `go` on Arch). Termux-only packages are skipped on Linux.

> 🕰️ **Running since 2023** — first released in 2023 and continuously
> maintained and upgraded since then.

## ✨ Features

| | |
|---|---|
| 📱 **Termux + Linux** | Auto-detects Termux or your Linux package manager, translates package names, uses `sudo` on Linux when needed |
| 🎯 **Profiles** | `basic`, `standard` (recommended), `advanced`, `full`, plus single categories like `network` or `database` |
| 🆕 **Latest versions** | Package names are not pinned, so you always get the newest release your repository offers |
| 🐍 **Runs on every Python** | Python 2.7 and all Python 3.x — `python`, `python2` or `python3` can all start it |
| 🔁 **Safe to re-run** | Already-installed packages are skipped |
| 🛡️ **Resilient** | Unavailable/failed packages are reported at the end and never block the rest; on Termux a broken/unselected mirror is auto-fixed via the official mirrors |
| 👀 **Dry-run mode** | Preview exactly what would happen before installing anything |
| 🖼️ **Fresh-page banner** | Opens on a clean page with a compact colour banner: author photo, tool name, version and profile info |
| ↩️ **Back button** | Every sub-screen has **[B] Back** to the main menu; **[0] Exit** leaves the tool |
| 📖 **Readable source** | Plain Python, no obfuscation — read it before you run it |

## 🚀 Quick Start

### 📱 Termux

On a **fresh Termux install** no mirror is selected yet, and the
randomly picked mirror can still be syncing, which makes the first
`pkg update` fail with a file-size/hash mismatch. The commands below
handle that automatically: if the update fails, they switch the main
repository to the official Termux mirrors and retry. The tool itself
does the same mirror recovery whenever it refreshes the package list.

```bash
{ pkg update -y || { printf 'deb https://packages.termux.dev/apt/termux-main stable main\n' > "$PREFIX/etc/apt/sources.list" && pkg update -y; } || { printf 'deb https://packages-cf.termux.dev/apt/termux-main stable main\n' > "$PREFIX/etc/apt/sources.list" && pkg update -y; }; }
pkg install git python -y
git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git
cd Termux-Basic-Package-Setup
python XD-Setup.py
```

**Single command:**

```bash
{ pkg update -y || { printf 'deb https://packages.termux.dev/apt/termux-main stable main\n' > "$PREFIX/etc/apt/sources.list" && pkg update -y; } || { printf 'deb https://packages-cf.termux.dev/apt/termux-main stable main\n' > "$PREFIX/etc/apt/sources.list" && pkg update -y; }; } && pkg install git python -y && rm -rf Termux-Basic-Package-Setup && git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git && cd Termux-Basic-Package-Setup && python XD-Setup.py
```

### 🐧 Linux

Debian/Ubuntu example — use your distro's package manager for the
first line:

```bash
sudo apt update && sudo apt install git python3 -y
git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git
cd Termux-Basic-Package-Setup
python3 XD-Setup.py
```

`python`, `python2` and `python3` all work — use whichever Python
version you already have installed. Then choose a profile from the
menu; **Standard** is the recommended starting point.

```text
What do you want to install?
  [1] Basic     - core tools only
  [2] Standard  - core + programming languages (recommended)
  [3] Advanced  - standard + dev/media/Android tools + network
  [4] Full      - everything, including databases and fun tools
  [5] Network   - network/security tools only
  [6] List      - show all packages
  [0] Exit
```

## 🎯 Profiles

| Profile | Packages | Includes |
|---|---:|---|
| **basic** | 19 | Core tools only |
| **standard** ⭐ | 31 | Core + programming languages |
| **advanced** | 74 | Standard + dev/media/Android tools + network + utilities |
| **full** | 82 | Everything, including databases and fun tools |

Package counts are for Termux; on Linux the 3 Termux-only packages
(`termux-tools`, `termux-api`, `proot-distro`) are skipped.

## 🖥️ Supported Platforms

| Platform | Package manager |
|---|---|
| 📱 Termux (Android) | `pkg` |
| 🐧 Debian / Ubuntu / Kali | `apt` |
| 🐧 Fedora / RHEL | `dnf` |
| 🐧 Arch / Manjaro | `pacman` |
| 🐧 openSUSE | `zypper` |
| 🐧 Alpine | `apk` |

## 📋 Requirements

- Termux (from [F-Droid](https://f-droid.org/packages/com.termux/) or
  the official
  [Termux GitHub releases](https://github.com/termux/termux-app/releases);
  the old Play Store build is outdated) **or** a Linux distribution
  with apt, dnf, pacman, zypper or apk, plus Python 3 (or Python 2.7)
  and git
- An internet connection and enough free storage for the profile you
  pick (`advanced`/`full` are large — over 1 GB with all languages,
  databases and media tools)

## 🛠️ Usage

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
python XD-Setup.py --with-python2     # also install Python 2.7 (old tools)
```

| Option | Meaning |
|---|---|
| `-p`, `--profile NAME` | Profile or category to install |
| `-l`, `--list` | List packages and exit |
| `-n`, `--dry-run` | Show what would run, change nothing |
| `-y`, `--yes` | Do not ask for confirmation |
| `--no-upgrade` | Skip the system upgrade first |
| `--with-python2` | Also install Python 2.7 (end-of-life; old tools only) |
| `--storage` | Run `termux-setup-storage` at the end (Termux only) |
| `--no-clear` | Do not clear the screen before the banner |
| `-v`, `--version` | Show the tool version |

## 📦 What Gets Installed

| Category | Packages |
|---|---|
| 🧰 **core** | bash, coreutils, curl, wget, git, nano, vim, zip, unzip, tar, 7zip, openssl, openssh, gnupg, jq, tree, file, less, termux-tools |
| 💻 **languages** | python (latest Python 3), python-pip, nodejs (latest), php, ruby, perl, golang, openjdk-25, clang, make, cmake, pkg-config |
| 🌐 **network** | nmap, hydra, dnsutils, net-tools, iproute2, tor, w3m, bmon, whois, socat, netcat-openbsd |
| 🔧 **devtools** | neovim, zsh, gh, ripgrep, fd, fzf, bat, eza, rsync, ncdu, build-essential, gdb, binutils, ninja, autoconf, automake, libtool, rust, lua54, kotlin, gradle, android-tools, ffmpeg, imagemagick |
| 🗄️ **database** | libsqlite (SQLite), mariadb, postgresql, redis |
| 🧩 **utilities** | fish, proot, proot-distro, termux-api, tmux, htop, wcalc, bc |
| 🎉 **fun** | figlet, cowsay, toilet, cmatrix |

> 💡 Note: `termux-api` also needs the Termux:API Android app to do
> anything.

## 🕰️ History

| Year | Milestone |
|---|---|
| **2023** | First release — fixed package list for new Termux users |
| **v4** | Clean rewrite: profiles, modern package names, readable source |
| **v5** | Linux support, fresh-page colour banner, Back button, strict license |

See [CHANGELOG.md](CHANGELOG.md) for the full version history.

## ⚠️ Responsible Use

Network tools such as `nmap` and `hydra` are included for learning and
for testing systems **you own or have permission to test**. Using them
against other people's systems without permission may be illegal.

## 👤 Author

| | |
|---|---|
| **Author** | XD Jibon Mahmud |
| **GitHub** | [XD4RK-W4RR10R](https://github.com/XD4RK-W4RR10R) |
| **Company** | XDark Warrior |
| **Website** | https://xdark-warrior.github.io |
| **Twitter** | [@xdark_warrior](https://twitter.com/xdark_warrior) |
| **Running since** | 2023 |

## 📜 License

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
version 5.2.8 and later; earlier versions remain under the license
that accompanied them.

---

<div align="center">

**⭐ Thanks for using my tool! ⭐**

Running since 2023 · Made by XD Jibon Mahmud (XD4RK-W4RR10R)

</div>
