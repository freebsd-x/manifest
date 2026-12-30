# CI

FreeBSD-X is many repos built as one. CI lays them out the way this manifest
does, builds on a FreeBSD 15.1 VM (GitHub Actions with
[vmactions/freebsd-vm](https://github.com/vmactions/freebsd-vm)) and runs
every test suite except `runtime`, which needs a GPU.

| File | What it does |
|------|--------------|
| `../.github/workflows/ci.yml` | The workflow: on manifest pushes, nightly, by hand, and when another repo calls it |
| `caller.yml` | Copy to `.github/workflows/ci.yml` in another repo: its pushes and pull requests run CI with that repo at the commit pushed |
| `heads.py` | Reads which commit every repo's branch is at (no clone), waits until they stand still, and gives one digest of them |
| `checkout.py` | Clones every project into its manifest path (shallow), each at the commit `heads.py` read, or one of them at a given commit, and makes the linkfiles |
| `build-test.sh` | `meson setup` with `-Dtests=enabled`, compile, `meson test --no-suite runtime`; `--sanitize` for ASan + UBSan |
| `packages.txt` | The FreeBSD packages the build needs |

## When it runs

- **A push or pull request to a repo with `caller.yml`:** that repo at the pushed
  commit, every other repo at `main`.
- **Every half hour, the watch:** it reads where every repo's `main` is. A state it
  hasn't built, once nothing has been pushed for five minutes, is built and tested;
  one it has built is left alone (seconds, not a build). So a push to any repo is
  tested within the hour without that repo's own Actions.
  GitHub starts this repo's scheduled runs hours late (the nightly one about 4.6 hours), so
  the watch is also started from outside, by a crontab on the iMac:
  `gh workflow run ci.yml -R freebsd-x/manifest -f watch=true`. Started that way it does just
  what the scheduled one does; without `watch=true` a run by hand builds whatever is there.
- **A manifest push** that changes more than documents.
- **Nightly, at 03:17 in Korea:** an ASan + UBSan build as well, started from the iMac's
  crontab too (`gh workflow run ci.yml -R freebsd-x/manifest -f sanitize=true`), GitHub's own
  start being hours late. When the sanitizer job fails, the run is red. A run with the
  sanitizers waits in a line of its own, so the half-hourly watch goes on beside it.
- **By hand:** Actions → CI → Run workflow, optionally with the sanitizers.

## Run it locally

The same steps work on a FreeBSD machine:

```sh
python3 manifest/ci/checkout.py /tmp/ws                   # or --repo xserver --sha <commit>
pkg install $(cat manifest/ci/packages.txt)
sh manifest/ci/build-test.sh /tmp/ws
```

## When it's red

A failed run opens the issue **CI is red** in this repo (or adds to it), with the run
and the commits it tested; the next green run closes it. `gh issue list -R
freebsd-x/manifest` shows whether main is red now. The run's page lists the commits
it built, so the same state can be laid out again with `checkout.py --heads`.
