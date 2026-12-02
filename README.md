# Termux Basic Package Setup

<img src="XD%20Tools.jpg" width="175" align="right" alt="XD Tools">

**All-in-one basic package setup for Termux.**

New Termux users usually have to install dozens of packages one by one
before they can start programming or learning. This tool does that setup
in one run, grouped into profiles so you only install what you need.

Created by **XD Jibon Mahmud** ([XD4RK-W4RR10R](https://github.com/XD4RK-W4RR10R)).

## Features

- **Profiles** — `basic`, `standard` (recommended) and `full`, plus
  single categories such as `network` or `languages`
- **Modern package names** — updated for the current Termux repository
  (`openjdk-21` instead of the old `java`, `7zip` instead of `unrar`,
  no end-of-life Python 2, no duplicate packages)
- **Safe to re-run** — already-installed packages are skipped
- **Resilient** — a package that is unavailable or fails to install is
  reported at the end and does not block the rest of the setup
- **Readable source** — plain Python, no obfuscation; read it before you
  run it
- **Dry-run mode** — preview exactly what would happen first

## Requirements

- Termux installed from
  [F-Droid](https://f-droid.org/packages/com.termux/) or the official
  [Termux GitHub releases](https://github.com/termux/termux-app/releases)
  (the old Play Store build is outdated and its repositories no longer work)
- An internet connection and enough free storage for the profile you pick
  (`full` is large — several hundred MB with all languages)

## Install and run

```bash
pkg update && pkg install git python -y
git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git
cd Termux-Basic-Package-Setup
python XD-Setup.py
```

Then choose a profile from the menu. `Standard` is the recommended
starting point for most users.

### Single command

```bash
pkg install git python -y && rm -rf Termux-Basic-Package-Setup && git clone https://github.com/XD4RK-W4RR10R/Termux-Basic-Package-Setup.git && cd Termux-Basic-Package-Setup && python XD-Setup.py
```

## Usage

```bash
python XD-Setup.py                    # interactive menu
python XD-Setup.py --profile basic    # core tools only
python XD-Setup.py --profile standard # core + programming languages
python XD-Setup.py --profile full     # everything
python XD-Setup.py --profile network  # network tools only
python XD-Setup.py --list             # show packages, install nothing
python XD-Setup.py --dry-run          # preview commands, install nothing
python XD-Setup.py --profile full --yes --storage   # no prompts + storage
```

| Option | Meaning |
| --- | --- |
| `-p`, `--profile NAME` | Profile or category to install |
| `-l`, `--list` | List packages and exit |
| `-n`, `--dry-run` | Show what would run, change nothing |
| `-y`, `--yes` | Do not ask for confirmation |
| `--no-upgrade` | Skip `pkg update` / `pkg upgrade` first |
| `--storage` | Run `termux-setup-storage` at the end |
| `-v`, `--version` | Show the tool version |

## What gets installed

| Category | Packages |
| --- | --- |
| **core** | bash, coreutils, curl, wget, git, nano, vim, zip, unzip, tar, 7zip, openssl, openssh, gnupg, jq, tree, file, termux-tools |
| **languages** | python, nodejs-lts, php, ruby, perl, golang, openjdk-21, clang, make, cmake, pkg-config |
| **network** | nmap, hydra, dnsutils, net-tools, iproute2, tor, w3m, bmon, whois |
| **utilities** | fish, proot, proot-distro, termux-api, tmux, htop, wcalc, bc |
| **fun** | figlet, cowsay, toilet, cmatrix |

Profiles: `basic` = core · `standard` = core + languages ·
`full` = all categories.

> Note: `termux-api` also needs the Termux:API Android app to do anything.

## What changed in v4.0.0

The original 2023 release (v3.0) installed a fixed list with `apt`,
included end-of-life and renamed packages, listed some packages twice,
and shipped as an obfuscated script. v4.0.0 is a clean rewrite:

- Uses `pkg`, the package manager Termux recommends
- Updated/renamed packages, duplicates and dead packages removed
- Added Node.js LTS, 7zip, jq, tmux, proot-distro and more
- Profiles, `--list`, `--dry-run`, install summary and error reporting
- Source is readable — the old `XD-Setup-Enc.py` is gone

See [CHANGELOG.md](CHANGELOG.md) for details.

## Responsible use

Network tools such as `nmap` and `hydra` are included for learning and
for testing systems **you own or have permission to test**. Using them
against other people's systems without permission may be illegal.

## License

[Apache License 2.0](LICENSE)

Thanks for using my tool!
