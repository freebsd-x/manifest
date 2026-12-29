#!/usr/bin/env python3
"""Lay out the FreeBSD-X workspace from the manifest, as `repo sync` does.

    ci/checkout.py DEST [--repo NAME --sha SHA] [--heads FILE] [--manifest FILE]

Every <project> in default.xml is cloned (shallow, its revision or the
default) into DEST/<path>, and each <linkfile> becomes a symlink. With
--repo and --sha, that one project is checked out at SHA instead: the
commit a push or pull request is testing. With --heads (a file of ci/heads.py's),
every project is checked out at the commit it names there, so that what's built
is what was read, whatever is pushed meanwhile. Needs only git and python3, so
it runs on the CI host before the FreeBSD VM starts.
"""

import argparse
import os
import subprocess
import sys
import xml.etree.ElementTree as ET

SKIP = {"manifest", "packaging"}   # this checkout itself; packaging builds nothing


def git(*args, cwd=None):
    subprocess.run(["git", *args], cwd=cwd, check=True)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("dest")
    ap.add_argument("--manifest", default=os.path.join(here, "..", "default.xml"))
    ap.add_argument("--repo", help="project name to check out at --sha")
    ap.add_argument("--sha", help="commit for --repo")
    ap.add_argument("--heads", help="a file of ci/heads.py's: each project at its commit there")
    a = ap.parse_args()
    if bool(a.repo) != bool(a.sha):
        sys.exit("checkout: --repo and --sha go together")

    root = ET.parse(a.manifest).getroot()
    remotes = {r.get("name"): r.get("fetch").rstrip("/") for r in root.iter("remote")}
    default = root.find("default")
    d_remote = default.get("remote") if default is not None else None
    d_rev = default.get("revision", "main") if default is not None else "main"

    heads = {}
    if a.heads:
        heads = dict(line.split() for line in open(a.heads) if line.strip())
    if a.repo:
        heads[a.repo] = a.sha

    os.makedirs(a.dest, exist_ok=True)
    names = set()
    for p in root.iter("project"):
        name, path = p.get("name"), p.get("path", p.get("name"))
        names.add(name)
        # (Other people's code, not built with the desktop: default.xml's "External".)
        if name in SKIP or "notdefault" in (p.get("groups") or "").split(","):
            continue
        url = f"{remotes[p.get('remote', d_remote)]}/{name}.git"
        target = os.path.join(a.dest, path)
        if name in heads:
            print(f"checkout: {path} at {heads[name]}", flush=True)
            os.makedirs(target, exist_ok=True)
            git("init", "-q", target)
            git("fetch", "-q", "--depth", "1", url, heads[name], cwd=target)
            git("checkout", "-q", "FETCH_HEAD", cwd=target)
        else:
            rev = p.get("revision", d_rev)
            print(f"checkout: {path} ({rev})", flush=True)
            git("clone", "-q", "--depth", "1", "--branch", rev, url, target)
        for lf in p.iter("linkfile"):
            link = os.path.join(a.dest, lf.get("dest"))
            os.makedirs(os.path.dirname(link) or ".", exist_ok=True)
            if os.path.lexists(link):
                os.remove(link)
            os.symlink(os.path.relpath(os.path.join(target, lf.get("src")),
                                       os.path.dirname(link) or "."), link)

    if a.repo and a.repo not in names:
        sys.exit(f"checkout: {a.repo} is not in the manifest")


if __name__ == "__main__":
    main()
