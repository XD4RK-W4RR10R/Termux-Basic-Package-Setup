#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Termux Basic Package Setup
==========================

Install the common packages a new Termux or Linux user needs, grouped
into profiles so nobody has to install everything one by one -- or
install heavy tools they will never use.

Supported platforms: Termux (pkg) and Linux distributions using
apt (Debian/Ubuntu/Kali), dnf (Fedora/RHEL), pacman (Arch/Manjaro),
zypper (openSUSE) or apk (Alpine). Package names are translated per
platform automatically; Termux-only packages are skipped on Linux.

Created by XD Jibon Mahmud (XD4RK-W4RR10R).

Copyright (c) 2023-2026 XD Jibon Mahmud (XD4RK-W4RR10R).
All rights reserved, except for the limited permissions in the
LICENSE file. Anyone who copies this code or uses it in their own
project MUST give clear credit to XD Jibon Mahmud (XD4RK-W4RR10R)
and link to the original repository, as specified in LICENSE.
Credit does not transfer ownership, and making an identical or
substantially identical clone/remake of this tool is not permitted.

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

VERSION = "5.2.8"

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
# (24x24, ANSI-256 colour indices, base64-encoded).
AVATAR_WIDTH = 24
AVATAR_HEIGHT = 24
AVATAR_DATA = (
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBA7EBDoEBAQEBAQEBAQ"
    "EBAQEBAQEBD5/+fn5+f/+ekQEBAQEBAQEBAQEBAQEJGXO5H+/5E7kfAQEBAQEBAQ"
    "EBAQEBAQEJG8+5G8vJG8vDsQEBAQEBAQEBAQEBAQEJHnZmbn55E7vJEQEBAQEBAQ"
    "EBAQEBAQEJHnvP7n5/+855EQEBAQEBAQEBAQEBAQEDu85+fn5+fn4DsQEBAQEBAQ"
    "EBAQEBAQEBCRZvtmO2aRZu0QEBAQEBAQEBAQEBAQEBCR52ZmvGZmvOoQEBAQEBAQ"
    "EBAQEBAQEBAQ+ufnO+fnOxAQEBAQEBAQEBAQEBAQEBAQEDv+Zrw7EBAQEBAQEBAQ"
    "EBAQEBAQEBAQ6BDp6+kQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBDpEBA7kTsQEBAQEBAQEBAQEBAQEBAQO7y8Zmbg4OeREBAQEBAQEBAQ"
    "EBAQEBDz55Gu2afLy9LnvO8QEBAQEBAQEBAQ6ZHnvJinysrKxMu85+e8OxAQEBAQ"
    "EBAQ7ufn5+eKoMTExObn5+fnvOgQEBAQEBAQ6Pvn5+fntcvErZGRZma8ZhAQEBAQ"
    "EBAQEOnt7hAQEGZfEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
    "EBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQ"
)

# Author details exactly as given on the GitHub profile
# (github.com/XD4RK-W4RR10R, checked 2026-12-02).
AUTHOR_DETAILS = [
    ("Author", "XD Jibon Mahmud"),
    ("Company", "XDark Warrior"),
    ("Twitter", "@xdark_warrior"),
    ("Location", "International"),
    ("Hireable", "Yes"),
    ("Website", "xdark-warrior.github.io"),
    ("GitHub", "github.com/XD4RK-W4RR10R"),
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


def clear_screen():
    """Open on a fresh page: hide everything above the banner.

    Clears the terminal and its scrollback so earlier output (the
    git clone / pkg install lines) is no longer shown. Only when
    output is a real terminal; redirected output is left alone.
    """
    if sys.stdout.isatty():
        sys.stdout.write("\033[3J\033[2J\033[H")
        sys.stdout.flush()


def banner():
    """Compact mobile banner: photo on one side, info on the other.

    Shown first when the tool runs; the menu / install process
    follows below it.
    """
    width = 60
    inner = width - 2
    right_width = inner - AVATAR_WIDTH - 3

    def info_line(label, value):
        return "{0}{1} {2}".format(
            paint("{0:<9}".format(label), "96;1"),
            paint(":", "95;1"),
            paint(value, "92;1"))

    tool_name_top = " ".join("TERMUX-BASIC")
    tool_name_bottom = " ".join("PACKAGE-SETUP")
    right = [
        (colorize(tool_name_top, len(tool_name_top)), len(tool_name_top)),
        (colorize(tool_name_bottom, len(tool_name_bottom)),
         len(tool_name_bottom)),
        (paint("Version v{0}".format(VERSION), "93;1"),
         len("Version v{0}".format(VERSION))),
        ("", 0),
    ]
    for label, value in AUTHOR_DETAILS[:5]:
        right.append((info_line(label, value),
                      9 + 2 + len(value)))

    write_line(colorize("\u2554" + "\u2550" * inner + "\u2557", width))
    avatar = avatar_lines()
    rows = max(len(avatar), len(right))
    for index in range(rows):
        left = avatar[index] if index < len(avatar) else " " * AVATAR_WIDTH
        if index < len(right):
            text, visible = right[index]
        else:
            text, visible = "", 0
        write_line(colorize("\u2551", width) + " " + left + "  " + text
                   + " " * (right_width - visible)
                   + colorize("\u2551", width))
    for label, value in AUTHOR_DETAILS[5:]:
        text = info_line(label, value)
        visible = 9 + 2 + len(value)
        write_line(colorize("\u2551", width) + "  " + text
                   + " " * (inner - 2 - visible)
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


# Package names that differ outside Termux, per package manager.
# None means "not available / not needed on this platform" (skipped
# and reported). Names not listed here are the same everywhere.
PACKAGE_MAP = {
    "apt": {
        "termux-tools": None, "termux-api": None, "proot-distro": None,
        "python": "python3", "python-pip": "python3-pip",
        "openjdk-25": "default-jdk", "7zip": "p7zip-full",
        "fd": "fd-find", "lua54": "lua5.4", "android-tools": "adb",
        "libsqlite": "sqlite3", "mariadb": "mariadb-server",
        "redis": "redis-server", "rust": "cargo",
        "openssh": "openssh-client",
        "ninja": "ninja-build",
    },
    "dnf": {
        "termux-tools": None, "termux-api": None, "proot-distro": None,
        "python": "python3", "python-pip": "python3-pip",
        "python2": "python2.7",
        "openjdk-25": "java-latest-openjdk-devel", "7zip": "p7zip",
        "dnsutils": "bind-utils", "iproute2": "iproute",
        "netcat-openbsd": "netcat", "pkg-config": "pkgconf-pkg-config",
        "build-essential": "gcc", "fd": "fd-find", "lua54": "lua",
        "libsqlite": "sqlite", "mariadb": "mariadb-server",
        "postgresql": "postgresql-server", "rust": "cargo",
        "ninja": "ninja-build", "gnupg": "gnupg2",
    },
    "pacman": {
        "termux-tools": None, "termux-api": None, "proot-distro": None,
        "golang": "go", "openjdk-25": "jdk-openjdk",
        "pkg-config": "pkgconf", "dnsutils": "bind",
        "netcat-openbsd": "openbsd-netcat",
        "build-essential": "base-devel", "lua54": "lua",
        "libsqlite": "sqlite", "gh": "github-cli",
    },
    "zypper": {
        "termux-tools": None, "termux-api": None, "proot-distro": None,
        "python": "python3", "python-pip": "python3-pip",
        "golang": "go", "openjdk-25": "java-openjdk",
        "7zip": "p7zip", "dnsutils": "bind-utils",
        "build-essential": "gcc", "fd": "fd",
        "libsqlite": "sqlite3", "postgresql": "postgresql-server",
        "rust": "cargo", "ninja": "ninja",
    },
    "apk": {
        "termux-tools": None, "termux-api": None, "proot-distro": None,
        "python": "python3", "python-pip": "py3-pip",
        "golang": "go", "openjdk-25": "openjdk21",
        "pkg-config": "pkgconf", "dnsutils": "bind-tools",
        "build-essential": "build-base", "lua54": "lua5.4",
        "libsqlite": "sqlite", "gh": "github-cli", "rust": "cargo",
    },
}

# Install/update commands per package manager. "update" refreshes the
# package index, "upgrade" upgrades installed packages, "install"
# takes package names appended at the end.
MANAGER_COMMANDS = {
    "pkg":    {"update": ["pkg", "update"],
               "upgrade": ["pkg", "upgrade", "-y"],
               "install": ["pkg", "install", "-y"]},
    "apt":    {"update": ["apt-get", "update"],
               "upgrade": ["apt-get", "upgrade", "-y"],
               "install": ["apt-get", "install", "-y"]},
    "dnf":    {"update": None,
               "upgrade": ["dnf", "upgrade", "-y"],
               "install": ["dnf", "install", "-y"]},
    "pacman": {"update": None,
               "upgrade": ["pacman", "-Syu", "--noconfirm"],
               "install": ["pacman", "-S", "--needed", "--noconfirm"]},
    "zypper": {"update": ["zypper", "--non-interactive", "refresh"],
               "upgrade": ["zypper", "--non-interactive", "update"],
               "install": ["zypper", "--non-interactive", "install"]},
    "apk":    {"update": ["apk", "update"],
               "upgrade": ["apk", "upgrade"],
               "install": ["apk", "add"]},
}

# Official Termux mirrors used only when the currently selected mirror
# cannot refresh the package index (for example on a fresh Termux
# install where no mirror was selected yet and the randomly picked
# mirror is still syncing, which makes apt fail with a file-size/hash
# mismatch). The primary host is tried first, then its Cloudflare
# mirror. If both fail, the original sources.list is restored.
TERMUX_OFFICIAL_MIRRORS = [
    "https://packages.termux.dev/apt/termux-main",
    "https://packages-cf.termux.dev/apt/termux-main",
]


def termux_sources_path():
    prefix = os.environ.get("PREFIX") or \
        "/data/data/com.termux/files/usr"
    return os.path.join(prefix, "etc", "apt", "sources.list")


def update_package_index(manager, prefix, commands, dry_run=False):
    """Refresh the package index, recovering from a broken mirror.

    On Termux, if `pkg update` fails, switch the main repository to
    the official mirrors one by one and retry, so a fresh install
    with no (or a still-syncing) mirror selected does not block the
    whole setup. Returns True when the index refreshed cleanly.
    """
    if not commands["update"]:
        return True
    if run(prefix + commands["update"], dry_run) == 0:
        return True
    if manager != "pkg" or dry_run:
        print(paint("Package list update failed; continuing anyway.",
                    "91"))
        return False

    print(paint("Package list update failed -- the selected Termux "
                "mirror may not be selected yet or may still be "
                "syncing. Trying the official mirrors...", "93"))
    sources = termux_sources_path()
    original = None
    try:
        with open(sources) as handle:
            original = handle.read()
    except (IOError, OSError):
        pass
    for mirror in TERMUX_OFFICIAL_MIRRORS:
        try:
            with open(sources, "w") as handle:
                handle.write("deb {0} stable main\n".format(mirror))
        except (IOError, OSError):
            print(paint("Could not write {0}; run termux-change-repo "
                        "to pick a working mirror.".format(sources),
                        "91"))
            return False
        print(paint("Switched main repository to {0}".format(mirror),
                    "96"))
        if run(prefix + commands["update"]) == 0:
            print(paint("Mirror fixed; package list updated.", "92"))
            return True
    if original is not None:
        try:
            with open(sources, "w") as handle:
                handle.write(original)
        except (IOError, OSError):
            pass
    print(paint("Official mirrors did not work either; run "
                "termux-change-repo to pick a working mirror, then "
                "run this tool again.", "91"))
    return False


def detect_platform():
    """Return (platform_name, package_manager or None)."""
    if is_termux():
        return "Termux", "pkg"
    for manager, command in [("apt", "apt-get"), ("dnf", "dnf"),
                             ("pacman", "pacman"), ("zypper", "zypper"),
                             ("apk", "apk")]:
        if which(command) is not None:
            name = "Linux"
            try:
                with open("/etc/os-release") as handle:
                    for line in handle:
                        if line.startswith("PRETTY_NAME="):
                            name = line.split("=", 1)[1].strip().strip('"')
                            break
            except (IOError, OSError):
                pass
            return name, manager
    return "unknown", None


def sudo_prefix(manager):
    """Linux package managers need root; use sudo when not root."""
    if manager in (None, "pkg"):
        return []
    try:
        if os.geteuid() == 0:
            return []
    except AttributeError:
        return []
    if which("sudo") is not None:
        return ["sudo"]
    print(paint("Warning: not running as root and sudo not found; "
                "installs will probably fail.", "91"))
    return []


def translate_packages(packages, manager):
    """Map Termux package names to this platform's names.

    Returns (translated, skipped) with duplicates removed.
    """
    mapping = PACKAGE_MAP.get(manager, {})
    translated = []
    skipped = []
    for package in packages:
        name = mapping.get(package, package)
        if name is None:
            skipped.append(package)
        elif name not in translated:
            translated.append(name)
    return translated, skipped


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


def is_installed(package, manager):
    if manager in ("pkg", "apt"):
        if which("dpkg-query") is None:
            return False
        code, output = capture(
            ["dpkg-query", "-W", "-f=${Status}", package])
        return code == 0 and "install ok installed" in output
    if manager in ("dnf", "zypper"):
        return capture(["rpm", "-q", package])[0] == 0
    if manager == "pacman":
        return capture(["pacman", "-Q", package])[0] == 0
    if manager == "apk":
        return capture(["apk", "info", "-e", package])[0] == 0
    return False


def is_available(package, manager):
    """True if the configured repositories know this package.

    For dnf/zypper there is no cheap exact check, so we assume
    available and let the install step report failures.
    """
    if manager in ("pkg", "apt"):
        if which("apt-cache") is None:
            return True
        code, output = capture(["apt-cache", "show", package])
        if code == 0 and output.strip():
            return True
        code, output = capture(["apt-cache", "showpkg", package])
        providers = output.partition("Reverse Provides:")[2]
        return bool(providers.strip())
    if manager == "pacman":
        return capture(["pacman", "-Si", package])[0] == 0
    if manager == "apk":
        code, output = capture(["apk", "search", "--exact", package])
        return code == 0 and bool(output.strip())
    return True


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


def install(profile, manager, dry_run=False, upgrade=True, extra=None):
    packages, skipped = translate_packages(
        packages_for(profile, extra), manager)
    commands = MANAGER_COMMANDS[manager]
    prefix = sudo_prefix(manager)
    if manager == "apt":
        os.environ.setdefault("DEBIAN_FRONTEND", "noninteractive")
    print("\nProfile '{0}': {1} packages".format(profile, len(packages)))
    print(", ".join(packages))
    if skipped:
        print("Skipped on this platform: {0}".format(", ".join(skipped)))

    if upgrade:
        update_package_index(manager, prefix, commands, dry_run)
        if run(prefix + commands["upgrade"], dry_run) != 0:
            print(paint("Upgrade reported problems; continuing anyway.",
                        "91"))
    elif commands["update"]:
        # Still refresh the index so installs find current packages.
        update_package_index(manager, prefix, commands, dry_run)

    if dry_run:
        run(prefix + commands["install"] + packages, dry_run=True)
        print("\nDry run only -- nothing was installed.")
        return 0

    already = [p for p in packages if is_installed(p, manager)]
    todo = [p for p in packages if p not in already]
    available = [p for p in todo if is_available(p, manager)]
    unavailable = [p for p in todo if p not in available]

    failed = []
    if available:
        # One batch install is much faster; if it fails, retry one by one
        # so a single broken package cannot block the rest.
        if run(prefix + commands["install"] + available) != 0:
            print(paint("\nBatch install failed; retrying one by one...",
                        "93"))
            for package in available:
                if run(prefix + commands["install"] + [package]) != 0:
                    failed.append(package)
    installed_now = [p for p in available if p not in failed]

    print(paint("\n--- Summary ---", "96;1"))
    print("Already installed : {0}".format(len(already)))
    print("Installed now     : {0}".format(len(installed_now)))
    if skipped:
        print("Skipped (platform): {0}".format(", ".join(skipped)))
    if unavailable:
        print("Not available     : {0}".format(", ".join(unavailable)))
    if failed:
        print(paint("Failed            : {0}".format(", ".join(failed)),
                    "91"))
        print("Check your connection/mirror, then run the tool again.")
        return 1
    print(paint("Setup complete. Happy hacking -- ethically!", "92"))
    print("\nNext steps:")
    print("  python3 --version   git --version   node --version")
    print("  Run this tool again anytime to add another profile:")
    print("  python3 XD-Setup.py --profile advanced")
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
        "  [6] List      - show all packages\n"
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


def back_or_exit():
    """Sub-menu footer: [B] Back to main menu, [0] Exit.

    Returns True to go back to the main menu, False to exit.
    """
    while True:
        print()
        print("  {0} Back to main menu".format(paint("[B]", "96;1")))
        print("  {0} Exit".format(paint("[0]", "91;1")))
        try:
            choice = input("Enter your choice [B]: ").strip().lower() or "b"
        except (EOFError, KeyboardInterrupt):
            print()
            return False
        if choice in ("b", "back"):
            return True
        if choice == "0":
            return False
        print(paint("Invalid choice.", "91"))


def profile_action(profile):
    """Profile screen footer: install, back, or exit.

    Returns "install", "back" or "exit".
    """
    while True:
        print()
        print("  {0} Install '{1}' profile".format(
            paint("[Y]", "92;1"), profile))
        print("  {0} Back to main menu".format(paint("[B]", "96;1")))
        print("  {0} Exit".format(paint("[0]", "91;1")))
        try:
            choice = input("Enter your choice [Y]: ").strip().lower() or "y"
        except (EOFError, KeyboardInterrupt):
            print()
            return "exit"
        if choice in ("y", "yes"):
            return "install"
        if choice in ("b", "back", "n", "no"):
            return "back"
        if choice == "0":
            return "exit"
        print(paint("Invalid choice.", "91"))


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Install basic Termux/Linux packages by profile.",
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
        help="skip the system upgrade before installing",
    )
    parser.add_argument(
        "--with-python2",
        action="store_true",
        help="also install Python 2.7 (end-of-life; only for old tools)",
    )
    parser.add_argument(
        "--storage",
        action="store_true",
        help="also run termux-setup-storage at the end (Termux only)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="run even if no supported package manager was detected",
    )
    parser.add_argument(
        "--no-clear",
        action="store_true",
        help="do not clear the screen before showing the banner",
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version="%(prog)s {0}".format(VERSION),
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if not args.no_clear:
        clear_screen()
    banner()

    if args.list:
        print_catalogue(args.profile)
        return 0

    platform_name, manager = detect_platform()
    if manager is None:
        if args.force:
            manager = "pkg"
        elif args.dry_run:
            manager = "apt"
        else:
            print(paint(
                "\nNo supported package manager found. This tool works "
                "on Termux and on Linux with apt, dnf, pacman, zypper "
                "or apk.\nUse --list or --dry-run to preview it.",
                "91"))
            return 2
    print(paint("  Platform: {0} ({1})".format(platform_name, manager),
                "96"))

    extra = ["python2"] if args.with_python2 else []
    if extra:
        print(paint(
            "\nNote: Python 2.7 is end-of-life and receives no security "
            "fixes.\nIt will be installed only because --with-python2 "
            "was given.", "93"))

    def run_profile(profile):
        result = install(
            profile,
            manager,
            dry_run=args.dry_run,
            upgrade=not args.no_upgrade,
            extra=extra,
        )
        if manager == "pkg" and (args.storage or (
            result == 0
            and not args.dry_run
            and sys.stdin.isatty()
            and confirm("\nSet up shared storage access too?", args.yes)
        )):
            setup_storage(args.dry_run)
        return result

    # Non-interactive: profile given on the command line, or no tty.
    if args.profile is not None or not sys.stdin.isatty():
        profile = args.profile or "standard"
        print("\nProfile '{0}': {1} packages ({2})".format(
            profile, len(packages_for(profile, extra)),
            ", ".join(PROFILES[profile])))
        print("Use --list to see every package name.")
        if extra:
            print("  extra: python2")
        if not args.dry_run and not confirm(
                "\nInstall the '{0}' profile?".format(profile), args.yes):
            print("Cancelled.")
            return 0
        return run_profile(profile)

    # Interactive main menu. Every sub-screen has a Back option that
    # returns here; [0] Exit leaves the tool.
    while True:
        profile = choose_profile_interactively()
        if profile is None:
            print("Cancelled.")
            return 0
        if profile == "invalid":
            print(paint("Invalid choice.", "91"))
            continue
        if profile == "list":
            print_catalogue()
            if not back_or_exit():
                return 0
        else:
            print("\nProfile '{0}': {1} packages ({2})".format(
                profile, len(packages_for(profile, extra)),
                ", ".join(PROFILES[profile])))
            print("Use --list to see every package name.")
            if extra:
                print("  extra: python2")
            if args.yes:
                action = "install"
            else:
                action = profile_action(profile)
            if action == "exit":
                print("Cancelled.")
                return 0
            if action == "install":
                run_profile(profile)
                if not back_or_exit():
                    return 0
        # Back to the main menu on a fresh page.
        if not args.no_clear:
            clear_screen()
        banner()
        print(paint("  Platform: {0} ({1})".format(platform_name, manager),
                    "96"))


if __name__ == "__main__":
    sys.exit(main())
