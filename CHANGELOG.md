# Changelog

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
