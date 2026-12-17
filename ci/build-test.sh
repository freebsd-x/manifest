#!/bin/sh
# ci/build-test.sh — build the workspace and run its tests (FreeBSD).
#
#   ci/build-test.sh WORKSPACE [--sanitize]
#
# WORKSPACE is laid out by ci/checkout.py. Builds with -Dtests=enabled and
# runs every suite but `runtime`, which needs a GPU (CI VMs have none).
# --sanitize builds with ASan + UBSan into a separate folder.
# Runs the same on a developer machine as in CI.

set -eu

WS=${1:?usage: build-test.sh WORKSPACE [--sanitize]}
SAN=${2:-}
cd "$WS"

if [ "$SAN" = --sanitize ]; then
    B=_ci_san
    set -- -Db_sanitize=address,undefined -Db_lundef=false --buildtype=debug
    export ASAN_OPTIONS=detect_leaks=0:abort_on_error=1
    export UBSAN_OPTIONS=print_stacktrace=1:halt_on_error=1
    TIMEOUT=20   # (the JavaScript fuzz tests: 17 minutes, against 4)
else
    B=_ci
    set -- --buildtype=debugoptimized
    TIMEOUT=2
fi

echo "=== meson setup $B ==="
meson setup "$B" -Dtests=enabled "$@"

echo "=== compile ==="
meson compile -C "$B" -j "$(sysctl -n hw.ncpu)"

echo "=== test (all but runtime) ==="
meson test -C "$B" --no-rebuild --no-suite runtime --print-errorlogs \
    --timeout-multiplier "$TIMEOUT" --num-processes "$(sysctl -n hw.ncpu)"
