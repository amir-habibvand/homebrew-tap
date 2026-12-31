#!/usr/bin/env python3
"""Sets the ready-made builds ("bottles") in a formula.

bottle.py <formula>                      Removes them, because they belong to the last version.
bottle.py <formula> <root url> <folder>  Adds the ones in the folder, as `brew bottle --json` made them,
                                         and gives the files the names that Homebrew downloads.

The builds come from a job that runs the code of the app and its dependencies, so nothing in them
is trusted here, except that they are what that job built.
"""
import hashlib
import json
import pathlib
import re
import sys

BLOCK = re.compile(r"^  bottle do\n(.*?)^  end\n\n?", re.M | re.S)
LINE = re.compile(r'^    sha256 cellar: :(any|any_skip_relocation), (\w+): "([0-9a-f]{64})"$', re.M)

# Homebrew takes the first build in the list that is not too new for the Mac, so the newest comes first.
# A macOS that is not listed here counts as newer than these.
OLD_TO_NEW = ["sequoia", "tahoe"]


def age(tag):
    system = tag.removeprefix("arm64_")
    return -OLD_TO_NEW.index(system) if system in OLD_TO_NEW else -len(OLD_TO_NEW)


def bottles(name, version, folder):
    for file in sorted(folder.glob("*.bottle.json")):
        [formula] = json.loads(file.read_text()).values()
        [(tag, info)] = formula["bottle"]["tags"].items()
        cellar = info.get("cellar", formula["bottle"]["cellar"])
        if not re.fullmatch(r"(arm64_)?[a-z]+", tag) or formula["bottle"]["rebuild"] != 0:
            sys.exit(f"{file}: unexpected tag or rebuild")
        if cellar not in ("any", "any_skip_relocation"):
            sys.exit(f"{file}: the build works only in {cellar!r}")
        build = folder / f"{name}--{version}.{tag}.bottle.tar.gz"
        sha = hashlib.sha256(build.read_bytes()).hexdigest()
        build.rename(folder / f"{name}-{version}.{tag}.bottle.tar.gz")
        yield tag, (cellar, sha)


def main():
    path, *rest = sys.argv[1:]
    path = pathlib.Path(path)
    text = path.read_text()
    old = BLOCK.search(text)
    text = BLOCK.sub("", text)
    if rest:
        root, folder = rest
        version = root.rpartition("/v")[2]
        # Another attempt of the same release may have added some already.
        known = {t: (c, s) for c, t, s in LINE.findall(old[1])} if old and f'root_url "{root}"' in old[1] else {}
        new = dict(bottles(path.stem, version, pathlib.Path(folder)))
        if not new:
            sys.exit(f"{folder}: there are no builds")
        lines = "".join(f'    sha256 cellar: :{c}, {t}: "{s}"\n' for t, (c, s) in sorted({**known, **new}.items(), key=lambda b: age(b[0])))
        block = f'  bottle do\n    root_url "{root}"\n{lines}  end\n\n'
        text, count = re.subn(r"^  depends_on ", lambda m: block + m[0], text, count=1, flags=re.M)
        if count != 1:
            sys.exit(f"{path}: cannot find the place for the builds")
    path.write_text(text)


main()
