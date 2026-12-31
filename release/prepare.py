#!/usr/bin/env python3
"""Prepares a release of the app in the current folder.

prepare.py <patch|minor|major> <notes file> [--allow-empty]

Raises the version in Cargo.toml and Cargo.lock, moves the "Unreleased" part of CHANGELOG.md
below a heading for the new version, writes that part to the notes file, and prints the version.
"""
import datetime
import pathlib
import re
import sys


def replace_once(path, pattern, new, flags=re.M):
    text, count = re.subn(pattern, lambda _: new, path.read_text(), count=1, flags=flags)
    if count != 1:
        sys.exit(f"{path}: cannot find {pattern!r}")
    path.write_text(text)


def main():
    bump, notes_file, *options = sys.argv[1:]
    cargo, lock, log = map(pathlib.Path, ("Cargo.toml", "Cargo.lock", "CHANGELOG.md"))
    package = re.search(r'^\[package\]\nname = "([\w-]+)"\nversion = "(\d+)\.(\d+)\.(\d+)"$', cargo.read_text(), re.M)
    if not package:
        sys.exit("Cargo.toml: cannot read the name and the version")
    name, old = package[1], [int(n) for n in package.groups()[1:]]
    at = ("major", "minor", "patch").index(bump)
    version = ".".join(map(str, old[:at] + [old[at] + 1] + [0] * (2 - at)))
    old = ".".join(map(str, old))

    text = log.read_text()
    unreleased = re.search(r"^## Unreleased\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not unreleased:
        sys.exit('CHANGELOG.md: the heading "## Unreleased" is missing')
    notes = unreleased[1].strip()
    if not notes and "--allow-empty" not in options:
        sys.exit('CHANGELOG.md: write what changed below "## Unreleased" first')

    replace_once(cargo, rf'^version = "{re.escape(old)}"$', f'version = "{version}"')
    replace_once(lock, rf'^name = "{name}"\nversion = "{re.escape(old)}"$', f'name = "{name}"\nversion = "{version}"')
    today = datetime.datetime.now(datetime.timezone.utc).date()
    log.write_text(f"{text[:unreleased.start()]}## Unreleased\n\n## {version} ({today})\n\n{notes}\n\n{text[unreleased.end():]}".rstrip() + "\n")
    update = f"```sh\nbrew update && brew upgrade {name}\n{name} quit; {name} start\n```"
    pathlib.Path(notes_file).write_text(f"{notes}\n\n{update}\n")
    print(version)


main()
