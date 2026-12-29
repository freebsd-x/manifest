#!/usr/bin/env python3
"""Which commit every FreeBSD-X repo's branch is at now, and one digest of them all.

    ci/heads.py OUT [--settle SECONDS] [--manifest FILE]

Writes a line "<project> <commit>" to OUT for every project that CI builds, read
with `git ls-remote` (nothing is cloned). With --settle, they are read again
SECONDS later, until two readings agree: a change that goes to several repos is
pushed one repo after another, and a build of half of it fails for no fault of
the code. Prints the digest, and gives it to a GitHub Actions step as `digest`.

The digest is of those commits and of what CI itself is made of (this folder, the
workflow, default.xml): a run is needed when it changes, and a change to the
manifest's documents alone doesn't change it.
"""

import argparse
import hashlib
import os
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

SKIP = {"manifest", "packaging"}   # as checkout.py


def projects(manifest):
    root = ET.parse(manifest).getroot()
    remotes = {r.get("name"): r.get("fetch").rstrip("/") for r in root.iter("remote")}
    default = root.find("default")
    d_remote = default.get("remote") if default is not None else None
    d_rev = default.get("revision", "main") if default is not None else "main"
    for p in root.iter("project"):
        name = p.get("name")
        if name in SKIP or "notdefault" in (p.get("groups") or "").split(","):
            continue
        yield name, f"{remotes[p.get('remote', d_remote)]}/{name}.git", p.get("revision", d_rev)


def read(manifest):
    lines = []
    for name, url, rev in projects(manifest):
        for attempt in range(3):   # (the network, now and then)
            got = subprocess.run(["git", "ls-remote", url, f"refs/heads/{rev}"], capture_output=True, text=True)
            if got.returncode == 0:
                break
            time.sleep(5)
        else:
            sys.exit(f"heads: {name}: {got.stderr.strip()}")
        sha = got.stdout.split()[0] if got.stdout.split() else ""
        if len(sha) != 40:
            sys.exit(f"heads: {name} has no branch {rev}")
        lines.append(f"{name} {sha}")
    return lines


def own(manifest):
    """What CI itself is made of, as bytes."""
    here = os.path.dirname(os.path.abspath(__file__))
    files = [os.path.join(here, f) for f in sorted(os.listdir(here))]
    files += [os.path.abspath(manifest), os.path.join(here, "..", ".github", "workflows", "ci.yml")]
    h = hashlib.sha256()
    for f in files:
        if os.path.isfile(f):
            h.update(os.path.basename(f).encode() + b"\0" + open(f, "rb").read() + b"\0")
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--settle", type=int, default=0)
    ap.add_argument("--manifest", default=os.path.join(here, "..", "default.xml"))
    a = ap.parse_args()

    lines = read(a.manifest)
    for _ in range(6 if a.settle else 0):
        time.sleep(a.settle)
        again = read(a.manifest)
        if again == lines:
            break
        moved = sorted({l.split()[0] for l in set(again) ^ set(lines)})
        print(f"heads: still being pushed to ({', '.join(moved)}): reading again", flush=True)
        lines = again
    else:
        if a.settle:
            print("heads: they never stood still: going on with the last reading", flush=True)

    with open(a.out, "w") as f:
        f.write("\n".join(lines) + "\n")
    digest = hashlib.sha256(("\n".join(lines) + "\n" + own(a.manifest)).encode()).hexdigest()[:32]
    print(f"heads: {len(lines)} repos, digest {digest}")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"digest={digest}\n")


if __name__ == "__main__":
    main()
