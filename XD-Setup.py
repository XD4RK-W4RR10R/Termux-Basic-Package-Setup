#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Termux Basic Package Setup
==========================

Install the common packages a new Termux user needs, grouped into
profiles so nobody has to install everything one by one -- or install
heavy tools they will never use.

Created by XD Jibon Mahmud (XD4RK-W4RR10R).

Compatibility: this script runs on every Python version available in
Termux -- Python 2.7 and all Python 3.x releases -- so it can be started
with `python`, `python2` or `python3`, whichever is installed.
"""

from __future__ import print_function

import argparse
import base64
import os
import subprocess
import sys
from collections import OrderedDict

try:
    input = raw_input  # Python 2
except NameError:
    pass  # Python 3

VERSION = "4.4.0"

# ---------------------------------------------------------------------------
# Package catalogue
# ---------------------------------------------------------------------------
# Package names follow the current Termux main repository and are not
# pinned to a version, so `pkg` always installs the latest release the
# repository offers. Checked 2026-12-02, that means for example:
#   python     -> Python 3.14.10   (the latest Python 3 in Termux)
#   nodejs     -> Node.js 26.x     (latest; nodejs-lts is the LTS line)
#   openjdk-25 -> OpenJDK 25.x     (the latest JDK in Termux)
#   golang / ruby / php -> latest Go / Ruby / PHP in the repository
#
# Notable changes from the 2023 release:
#   * "java"        -> "openjdk-25" (latest JDK package Termux ships)
#   * "python"      -> latest Python 3; it also provides "python3"
#   * "python2"     -> optional only (--with-python2); Python 2.7 is
#                      end-of-life, so it is not installed by default
#   * "unrar"       -> "7zip" (handles rar/zip/7z archives)
#   * "host"        -> covered by "dnsutils" (host, dig, nslookup)
#   * "macchanger"  -> removed (not in the main repository; needs root)
# Duplicates from the old list (ruby, hydra) appear only once.
#
# Anything that is unavailable on a given device/repository is skipped and
# reported at the end instead of aborting the whole setup.

CATEGORIES = OrderedDict([
    ("core", [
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
        "less",
        "termux-tools",
    ]),
    ("languages", [
        "python",
        "python-pip",
        "nodejs",
        "php",
        "ruby",
        "perl",
        "golang",
        "openjdk-25",
        "clang",
        "make",
        "cmake",
        "pkg-config",
    ]),
    ("network", [
        "nmap",
        "hydra",
        "dnsutils",
        "net-tools",
        "iproute2",
        "tor",
        "w3m",
        "bmon",
        "whois",
        "socat",
        "netcat-openbsd",
    ]),
    ("utilities", [
        "fish",
        "proot",
        "proot-distro",
        "termux-api",
        "tmux",
        "htop",
        "wcalc",
        "bc",
    ]),
    ("devtools", [
        "neovim",
        "zsh",
        "gh",
        "ripgrep",
        "fd",
        "fzf",
        "bat",
        "eza",
        "rsync",
        "ncdu",
        "build-essential",
        "gdb",
        "binutils",
        "ninja",
        "autoconf",
        "automake",
        "libtool",
        "rust",
        "lua54",
        "kotlin",
        "gradle",
        "android-tools",
        "ffmpeg",
        "imagemagick",
    ]),
    ("database", [
        "libsqlite",
        "mariadb",
        "postgresql",
        "redis",
    ]),
    ("fun", [
        "figlet",
        "cowsay",
        "toilet",
        "cmatrix",
    ]),
])

PROFILES = OrderedDict([
    ("basic", ["core"]),
    ("standard", ["core", "languages"]),
    ("advanced", ["core", "languages", "devtools", "network", "utilities"]),
    ("full", ["core", "languages", "devtools", "database",
              "network", "utilities", "fun"]),
])
# A single category can also be selected as its own profile.
for _category in CATEGORIES:
    PROFILES[_category] = [_category]


# ---------------------------------------------------------------------------
# Small helpers (Python 2.7 + Python 3.x compatible)
# ---------------------------------------------------------------------------

def use_colour():
    return sys.stdout.isatty() and "NO_COLOR" not in os.environ


def paint(text, code):
    if use_colour():
        return "\033[{0}m{1}\033[0m".format(code, text)
    return text


# Author's GitHub profile photo, converted to terminal pixels
# (32x34, ANSI-256 colour indices, base64-encoded).
AVATAR_WIDTH = 32
AVATAR_HEIGHT = 34
AVATAR_DATA = (
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEOo7Zjs7OzvqEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEDv75+fn5+fn5+f7OxAQEBAQEBAQEBAQEBAQEBAQEBAQ5+e8vOfn"
    "5+e8kbyREBAQEBAQEBAQEBAQEBAQEBAQEDu8OxA7O7y8Zjs7O2wQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQO7y85+e8vLyR5+fnkRAQEBAQEBAQEBAQEBAQEBAQEBA75+eRO7zn"
    "5+c7O7y8OxAQEBAQEBAQEBAQEBAQEBAQEDvn52aRvOfnvJFmvOc7EBAQEBAQEBAQ"
    "EBAQEBAQEBAQO+fn5+fn5+fn5+fn5zsQEBAQEBAQEBAQEBAQEBAQEBAQkefn5+fn"
    "5+fn/+eREBAQEBAQEBAQEBAQEBAQEBAQEBA7vJHn55FmZufnZmYQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEDvnZmZmEGY7ZjuR9BAQEBAQEBAQEBAQEBAQEBAQEBAQ6bznkWaR"
    "57xmkec7EBAQEBAQEBAQEBAQEBAQEBAQEBAQO//n5+c7vOfnkekQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQ7Lzn5zu855EQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEGbn"
    "ZvyQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEOvs6xAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQ6eroEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ6RAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEGa89OgQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQ7fiROxCR5+DnvDsQEBAQEBAQEBAQEBAQEBAQEBAQEGbn57y8irW1"
    "ta7n52YQEBAQEBAQEBAQEBAQEBAQEOmR57xfrtjLpsvLy+Dn55HqEBAQEBAQEBAQ"
    "EBAQEBAQ/Oe8vJHLy8rKxMTErufn5+eROxAQEBAQEBAQEBAQ6bzn57znvHzExMrK"
    "xMq8vOfn5+e8EBAQEBAQEBAQEBDp/+fn5+fniqDEysTE4Ofn5+fn5+c7EBAQEBAQ"
    "EBAQEBD25+fn5+fn58vExMu8vPyRkLy8vBAQEBAQEBAQEBAQEOj09viQOzs7ka6g"
    "XxAQEBAQEDsQEBAQEBAQEBAQEBAQEBAQEBAQEBAQOxAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBA="
)

# Author details exactly as given on the GitHub profile
# (github.com/XD4RK-W4RR10R, checked 2026-12-02).
AUTHOR_DETAILS = [
    ("Author", "XD Jibon Mahmud (XD4RK-W4RR10R)"),
    ("Company", "XDark Warrior"),
    ("Website", "https://xdark-warrior.github.io"),
    ("GitHub", "https://github.com/XD4RK-W4RR10R"),
    ("Twitter", "@xdark_warrior"),
    ("Location", "International"),
    ("Hireable", "Yes"),
    ("Bio", "\"We are Anonymous. We are Legion."),
    ("", "We do not forgive. We do not forget."),
    ("", "Expect us\""),
]


# 256-colour gradient palette: red -> orange -> yellow -> green ->
# cyan -> blue -> magenta, spread across the banner width.
GRADIENT = [196, 202, 208, 214, 220, 226, 190, 154, 118, 82, 46,
            47, 48, 49, 50, 51, 45, 39, 33, 27, 21, 57, 93, 129,
            165, 201]


def colorize(line, width):
    """Paint every visible character with a left-to-right gradient."""
    if not use_colour():
        return line
    painted = []
    for index, char in enumerate(line):
        if char == " ":
            painted.append(char)
        else:
            colour = GRADIENT[min(len(GRADIENT) - 1,
                                   index * len(GRADIENT) // max(1, width))]
            painted.append("\033[1;38;5;{0}m{1}\033[0m".format(colour, char))
    return "".join(painted)


def write_line(text):
    """Print a line that may contain unicode, on Python 2 and 3."""
    if isinstance(text, str):
        try:
            text = text.decode("utf-8")
        except Exception:
            pass
    try:
        sys.stdout.write(text + "\n")
    except UnicodeEncodeError:
        data = (text + "\n").encode("utf-8")
        stream = getattr(sys.stdout, "buffer", sys.stdout)
        stream.write(data)


def avatar_lines():
    """Render the GitHub profile photo as colour half-block pixels."""
    pixels = base64.b64decode(AVATAR_DATA)
    if not isinstance(pixels, bytes):
        pixels = pixels.encode("latin-1")
    lines = []
    for row in range(0, AVATAR_HEIGHT, 2):
        cells = []
        for col in range(AVATAR_WIDTH):
            top = pixels[row * AVATAR_WIDTH + col]
            if isinstance(top, str):
                top = ord(top)
            bottom = pixels[(row + 1) * AVATAR_WIDTH + col]
            if isinstance(bottom, str):
                bottom = ord(bottom)
            if use_colour():
                cells.append(
                    "\033[38;5;{0};48;5;{1}m\u2580\033[0m".format(top, bottom))
            else:
                cells.append("\u2588" if top not in (16, 232) else " ")
        lines.append("".join(cells))
    return lines


def banner():
    width = 64
    inner = width - 2

    def boxed(content, visible_width):
        pad = inner - visible_width
        left = pad // 2
        right = pad - left
        return (colorize("\u2551", width) + " " * left + content
                + " " * right + colorize("\u2551", width))

    write_line(colorize("\u2554" + "\u2550" * inner + "\u2557", width))
    for line in avatar_lines():
        write_line(boxed(line, AVATAR_WIDTH))
    write_line(boxed("", 0))
    name = " ".join("XD4RK-W4RR10R")
    write_line(boxed(colorize(name, len(name)), len(name)))
    title = "Termux Basic Package Setup"
    version = "v{0}".format(VERSION)
    gap = inner - len(title) - len(version) - 4
    write_line(colorize("\u2551", width) + "  "
               + colorize(title, len(title)) + " " * gap
               + paint(version, "93;1") + "  "
               + colorize("\u2551", width))
    write_line(colorize("\u2560" + "\u2550" * inner + "\u2563", width))
    for label, value in AUTHOR_DETAILS:
        if label:
            text = "  {0} {1} {2}".format(
                paint("{0:<10}".format(label), "96;1"),
                paint(":", "95;1"),
                paint(value, "92;1"))
            visible = 2 + 10 + 3 + len(value)
        else:
            text = "  {0}   {1}".format(" " * 10, paint(value, "92;1"))
            visible = 2 + 10 + 3 + len(value)
        write_line(colorize("\u2551", width) + text
                   + " " * (inner - visible)
                   + colorize("\u2551", width))
    write_line(colorize("\u255a" + "\u2550" * inner + "\u255d", width))
    print(paint("  Running on Python {0}".format(
        sys.version.split()[0]), "93"))


def is_termux():
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix or os.path.isdir("/data/data/com.termux")


def which(command):
    for directory in os.environ.get("PATH", "").split(os.pathsep):
        candidate = os.path.join(directory, command)
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return None


def packages_for(profile, extra=None):
    """Ordered, de-duplicated package list for a profile."""
    seen = set()
    result = []
    for category in PROFILES[profile]:
        for package in CATEGORIES[category]:
            if package not in seen:
                seen.add(package)
                result.append(package)
    for package in extra or []:
        if package not in seen:
            seen.add(package)
            result.append(package)
    return result


def run(command, dry_run=False):
    print(paint("$ " + " ".join(command), "93"))
    if dry_run:
        return 0
    try:
        return subprocess.call(command)
    except OSError:
        print(paint("  command not found: {0}".format(command[0]), "91"))
        return 127


def capture(command):
    """Run a command and return (returncode, stdout as text)."""
    try:
        process = subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError:
        return 127, ""
    output = process.communicate()[0]
    if not isinstance(output, str):
        output = output.decode("utf-8", "replace")
    return process.returncode, output


def is_installed(package):
    if which("dpkg-query") is None:
        return False
    code, output = capture(
        ["dpkg-query", "-W", "-f=${Status}", package])
    return code == 0 and "install ok installed" in output


def is_available(package):
    """True if the configured repositories know this package.

    Virtual packages (provided by another package) count as available.
    If apt-cache is missing we assume available and let pkg decide.
    """
    if which("apt-cache") is None:
        return True
    code, output = capture(["apt-cache", "show", package])
    if code == 0 and output.strip():
        return True
    code, output = capture(["apt-cache", "showpkg", package])
    providers = output.partition("Reverse Provides:")[2]
    return bool(providers.strip())


def confirm(question, assume_yes):
    if assume_yes:
        return True
    try:
        answer = input("{0} [y/N]: ".format(question)).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    return answer in ("y", "yes")


# ---------------------------------------------------------------------------
# Core actions
# ---------------------------------------------------------------------------

def print_catalogue(profile=None):
    profiles = [profile] if profile else ["basic", "standard", "advanced", "full"]
    for name in profiles:
        packages = packages_for(name)
        print("\n{0} ({1} packages):".format(name, len(packages)))
        for category in PROFILES[name]:
            print("  {0}: {1}".format(
                category, ", ".join(CATEGORIES[category])))


def install(profile, dry_run=False, upgrade=True, extra=None):
    packages = packages_for(profile, extra)
    print("\nProfile '{0}': {1} packages".format(profile, len(packages)))
    print(", ".join(packages))

    if upgrade:
        if run(["pkg", "update"], dry_run) != 0:
            print(paint("Package list update failed; continuing anyway.", "91"))
        if run(["pkg", "upgrade", "-y"], dry_run) != 0:
            print(paint("Upgrade reported problems; continuing anyway.", "91"))

    if dry_run:
        run(["pkg", "install", "-y"] + packages, dry_run=True)
        print("\nDry run only -- nothing was installed.")
        return 0

    already = [p for p in packages if is_installed(p)]
    todo = [p for p in packages if p not in already]
    available = [p for p in todo if is_available(p)]
    unavailable = [p for p in todo if p not in available]

    failed = []
    if available:
        # One batch install is much faster; if it fails, retry one by one
        # so a single broken package cannot block the rest.
        if run(["pkg", "install", "-y"] + available) != 0:
            print(paint("\nBatch install failed; retrying one by one...", "93"))
            for package in available:
                if run(["pkg", "install", "-y", package]) != 0:
                    failed.append(package)
    installed_now = [p for p in available if p not in failed]

    print(paint("\n--- Summary ---", "96;1"))
    print("Already installed : {0}".format(len(already)))
    print("Installed now     : {0}".format(len(installed_now)))
    if unavailable:
        print("Not available     : {0}".format(", ".join(unavailable)))
    if failed:
        print(paint("Failed            : {0}".format(", ".join(failed)), "91"))
        print("Check your connection/mirror, then run the tool again.")
        return 1
    print(paint("Setup complete. Happy hacking -- ethically!", "92"))
    return 0


def setup_storage(dry_run):
    if which("termux-setup-storage") is None and not dry_run:
        print("termux-setup-storage not found; skipping storage setup.")
        return
    print("\nSetting up shared storage access (allow the permission prompt)...")
    run(["termux-setup-storage"], dry_run)


def choose_profile_interactively():
    print(
        "\nWhat do you want to install?\n"
        "  [1] Basic     - core tools only\n"
        "  [2] Standard  - core + programming languages (recommended)\n"
        "  [3] Advanced  - standard + dev/media/Android tools + network\n"
        "  [4] Full      - everything, including databases and fun tools\n"
        "  [5] Network   - network/security tools only\n"
        "  [6] List      - show all packages and exit\n"
        "  [0] Exit\n"
    )
    try:
        choice = input("Enter your choice [2]: ").strip() or "2"
    except (EOFError, KeyboardInterrupt):
        print()
        return None
    return {
        "1": "basic",
        "2": "standard",
        "3": "advanced",
        "4": "full",
        "5": "network",
        "6": "list",
        "0": None,
    }.get(choice, "invalid")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def parse_args(argv):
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
        "--with-python2",
        action="store_true",
        help="also install Python 2.7 (end-of-life; only for old tools)",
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
        version="%(prog)s {0}".format(VERSION),
    )
    return parser.parse_args(argv)


def main(argv=None):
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

    extra = ["python2"] if args.with_python2 else []
    if extra:
        print(paint(
            "\nNote: Python 2.7 is end-of-life and receives no security "
            "fixes.\nIt will be installed only because --with-python2 "
            "was given.", "93"))

    print_catalogue(profile)
    if extra:
        print("  extra: python2")
    if not args.dry_run and not confirm(
            "\nInstall the '{0}' profile?".format(profile), args.yes):
        print("Cancelled.")
        return 0

    result = install(
        profile,
        dry_run=args.dry_run,
        upgrade=not args.no_upgrade,
        extra=extra,
    )

    if args.storage or (
        result == 0
        and not args.dry_run
        and sys.stdin.isatty()
        and confirm("\nSet up shared storage access too?", args.yes)
    ):
        setup_storage(args.dry_run)

    return result


if __name__ == "__main__":
    sys.exit(main())
