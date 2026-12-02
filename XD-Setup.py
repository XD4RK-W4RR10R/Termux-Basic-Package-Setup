#!/usr/bin/env python3
"""
Termux Basic Package Setup
==========================

Install the common packages a new Termux user needs, grouped into
profiles so nobody has to install everything one by one -- or install
heavy tools they will never use.

Created by XD Jibon Mahmud (XD4RK-W4RR10R).
Version 4.0.0 -- a modern, readable rewrite of the original 2023 tool.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

VERSION = "4.0.0"

# ---------------------------------------------------------------------------
# Package catalogue
# ---------------------------------------------------------------------------
# Package names follow the current Termux main repository. Notable changes
# from the 2023 release:
#   * "java"        -> "openjdk-21" (the JDK package Termux ships today)
#   * "python2"     -> removed (end of life since 2020)
#   * "python-dev"/"python3" -> removed ("python" is Python 3 and provides it)
#   * "unrar"       -> "7zip" (handles rar/zip/7z archives)
#   * "host"        -> covered by "dnsutils" (host, dig, nslookup)
#   * "macchanger"  -> removed (not in the main repository; needs root)
# Duplicates from the old list (ruby, hydra) appear only once.
#
# Anything that is unavailable on a given device/repository is skipped and
# reported at the end instead of aborting the whole setup.

CATEGORIES: dict[str, list[str]] = {
    "core": [
        "bash",
        "coreutils",
        "curl",
        "wget",
        "git",
        "nano",
        "vim",
        "zip",
        "unzip",
        "tar",
        "7zip",
        "openssl",
        "openssh",
        "gnupg",
        "jq",
        "tree",
        "file",
        "termux-tools",
    ],
    "languages": [
        "python",
        "nodejs-lts",
        "php",
        "ruby",
        "perl",
        "golang",
        "openjdk-21",
        "clang",
        "make",
        "cmake",
        "pkg-config",
    ],
    "network": [
        "nmap",
        "hydra",
        "dnsutils",
        "net-tools",
        "iproute2",
        "tor",
        "w3m",
        "bmon",
        "whois",
    ],
    "utilities": [
        "fish",
        "proot",
        "proot-distro",
        "termux-api",
        "tmux",
        "htop",
        "wcalc",
        "bc",
    ],
    "fun": [
        "figlet",
        "cowsay",
        "toilet",
        "cmatrix",
    ],
}

PROFILES: dict[str, list[str]] = {
    "basic": ["core"],
    "standard": ["core", "languages"],
    "full": ["core", "languages", "network", "utilities", "fun"],
    # A single category can also be selected as its own profile.
    **{name: [name] for name in CATEGORIES},
}


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def use_colour() -> bool:
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def paint(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if use_colour() else text


def banner() -> None:
    print(paint("=" * 56, "96"))
    print(paint("  Termux Basic Package Setup", "96;1"))
    print(f"  Version {VERSION}  |  Created by XD Jibon Mahmud")
    print(paint("=" * 56, "96"))


def is_termux() -> bool:
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.isdir("/data/data/com.termux")


def packages_for(profile: str) -> list[str]:
    """Ordered, de-duplicated package list for a profile."""
    seen: set[str] = set()
    result: list[str] = []
    for category in PROFILES[profile]:
        for package in CATEGORIES[category]:
            if package not in seen:
                seen.add(package)
                result.append(package)
    return result


def run(command: list[str], dry_run: bool = False) -> int:
    print(paint("$ " + " ".join(command), "93"))
    if dry_run:
        return 0
    try:
        return subprocess.run(command, check=False).returncode
    except FileNotFoundError:
        print(paint(f"  command not found: {command[0]}", "91"))
        return 127


def is_installed(package: str) -> bool:
    if shutil.which("dpkg-query") is None:
        return False
    result = subprocess.run(
        ["dpkg-query", "-W", "-f=${Status}", package],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0 and "install ok installed" in result.stdout


def is_available(package: str) -> bool:
    """True if the configured repositories know this package.

    Virtual packages (provided by another package) count as available.
    If apt-cache is missing we assume available and let pkg decide.
    """
    if shutil.which("apt-cache") is None:
        return True
    result = subprocess.run(
        ["apt-cache", "show", package],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode == 0 and result.stdout.strip():
        return True
    result = subprocess.run(
        ["apt-cache", "showpkg", package],
        capture_output=True,
        text=True,
        check=False,
    )
    _, _, providers = result.stdout.partition("Reverse Provides:")
    return bool(providers.strip())


def confirm(question: str, assume_yes: bool) -> bool:
    if assume_yes:
        return True
    try:
        answer = input(f"{question} [y/N]: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    return answer in {"y", "yes"}


# ---------------------------------------------------------------------------
# Core actions
# ---------------------------------------------------------------------------

def print_catalogue(profile: str | None = None) -> None:
    profiles = [profile] if profile else ["basic", "standard", "full"]
    for name in profiles:
        packages = packages_for(name)
        print(f"\n{name} ({len(packages)} packages):")
        for category in PROFILES[name]:
            print(f"  {category}: {', '.join(CATEGORIES[category])}")


def install(profile: str, *, dry_run: bool, upgrade: bool) -> int:
    packages = packages_for(profile)
    print(f"\nProfile '{profile}': {len(packages)} packages")
    print(", ".join(packages))

    if upgrade:
        if run(["pkg", "update"], dry_run) != 0:
            print(paint("Package list update failed; continuing anyway.", "91"))
        if run(["pkg", "upgrade", "-y"], dry_run) != 0:
            print(paint("Upgrade reported problems; continuing anyway.", "91"))

    if dry_run:
        run(["pkg", "install", "-y", *packages], dry_run=True)
        print("\nDry run only -- nothing was installed.")
        return 0

    already = [p for p in packages if is_installed(p)]
    todo = [p for p in packages if p not in already]
    available = [p for p in todo if is_available(p)]
    unavailable = [p for p in todo if p not in available]

    failed: list[str] = []
    if available:
        # One batch install is much faster; if it fails, retry one by one
        # so a single broken package cannot block the rest.
        if run(["pkg", "install", "-y", *available]) != 0:
            print(paint("\nBatch install failed; retrying one by one...", "93"))
            for package in available:
                if run(["pkg", "install", "-y", package]) != 0:
                    failed.append(package)
    installed_now = [p for p in available if p not in failed]

    print(paint("\n--- Summary ---", "96;1"))
    print(f"Already installed : {len(already)}")
    print(f"Installed now     : {len(installed_now)}")
    if unavailable:
        print(f"Not available     : {', '.join(unavailable)}")
    if failed:
        print(paint(f"Failed            : {', '.join(failed)}", "91"))
        print("Check your connection/mirror, then run the tool again.")
        return 1
    print(paint("Setup complete. Happy hacking -- ethically!", "92"))
    return 0


def setup_storage(dry_run: bool) -> None:
    if shutil.which("termux-setup-storage") is None and not dry_run:
        print("termux-setup-storage not found; skipping storage setup.")
        return
    print("\nSetting up shared storage access (allow the permission prompt)...")
    run(["termux-setup-storage"], dry_run)


def choose_profile_interactively() -> str | None:
    print(
        """
What do you want to install?
  [1] Basic     - core tools only
  [2] Standard  - core + programming languages (recommended)
  [3] Full      - everything, including network tools
  [4] Network   - network/security tools only
  [5] List      - show all packages and exit
  [0] Exit
"""
    )
    try:
        choice = input("Enter your choice [2]: ").strip() or "2"
    except (EOFError, KeyboardInterrupt):
        print()
        return None
    return {
        "1": "basic",
        "2": "standard",
        "3": "full",
        "4": "network",
        "5": "list",
        "0": None,
    }.get(choice, "invalid")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Install basic Termux packages by profile.",
    )
    parser.add_argument(
        "-p", "--profile",
        choices=sorted(PROFILES),
        help="profile to install (default: ask interactively)",
    )
    parser.add_argument(
        "-l", "--list",
        action="store_true",
        help="list the packages in each profile and exit",
    )
    parser.add_argument(
        "-n", "--dry-run",
        action="store_true",
        help="show what would run, without installing anything",
    )
    parser.add_argument(
        "-y", "--yes",
        action="store_true",
        help="do not ask for confirmation",
    )
    parser.add_argument(
        "--no-upgrade",
        action="store_true",
        help="skip 'pkg update' and 'pkg upgrade' before installing",
    )
    parser.add_argument(
        "--storage",
        action="store_true",
        help="also run termux-setup-storage at the end",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="run even if this does not look like Termux",
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    banner()

    if args.list:
        print_catalogue(args.profile)
        return 0

    if not is_termux() and not args.dry_run and not args.force:
        print(
            paint(
                "\nThis tool is meant to run inside Termux on Android.\n"
                "Use --list or --dry-run to preview it anywhere else.",
                "91",
            )
        )
        return 2

    profile = args.profile
    if profile is None:
        if not sys.stdin.isatty():
            profile = "standard"
        else:
            profile = choose_profile_interactively()
            if profile is None:
                print("Cancelled.")
                return 0
            if profile == "list":
                print_catalogue()
                return 0
            if profile == "invalid":
                print(paint("Invalid choice.", "91"))
                return 2

    print_catalogue(profile)
    if not args.dry_run and not confirm(
        f"\nInstall the '{profile}' profile?", args.yes
    ):
        print("Cancelled.")
        return 0

    result = install(profile, dry_run=args.dry_run, upgrade=not args.no_upgrade)

    if args.storage or (
        result == 0
        and not args.dry_run
        and sys.stdin.isatty()
        and confirm("\nSet up shared storage access too?", args.yes)
    ):
        setup_storage(args.dry_run)

    return result


if __name__ == "__main__":
    raise SystemExit(main())
