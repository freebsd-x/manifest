# CI

FreeBSD-X is many repos built as one. CI lays them out the way this manifest
does, builds on a FreeBSD 15.1 VM (GitHub Actions with
[vmactions/freebsd-vm](https://github.com/vmactions/freebsd-vm)) and runs
every test suite except `runtime`, which needs a GPU.

| File | What it does |
|------|--------------|
| `../.github/workflows/ci.yml` | The workflow: on manifest pushes, nightly, by hand, and when another repo calls it |
| `caller.yml` | Copy to `.github/workflows/ci.yml` in another repo: its pushes and pull requests run CI with that repo at the commit pushed |
| `checkout.py` | Clones every project into its manifest path (shallow), one of them at a given commit, and makes the linkfiles |
| `build-test.sh` | `meson setup` with `-Dtests=enabled`, compile, `meson test --no-suite runtime`; `--sanitize` for ASan + UBSan |
| `packages.txt` | The FreeBSD packages the build needs |

## When it runs

- **A push or pull request to a repo with `caller.yml`:** that repo at the pushed
  commit, every other repo at `main`.
- **Nightly, at 03:17 in Korea:** every repo at `main`, plus an ASan + UBSan
  build. The sanitizer job doesn't fail the run yet.
- **By hand:** Actions → CI → Run workflow, optionally with the sanitizers.

## Run it locally

The same steps work on a FreeBSD machine:

```sh
python3 manifest/ci/checkout.py /tmp/ws                   # or --repo xserver --sha <commit>
pkg install $(cat manifest/ci/packages.txt)
sh manifest/ci/build-test.sh /tmp/ws
```
