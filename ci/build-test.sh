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

echo "=== test (all but runtime and startup) ==="
# A failed test's log is cut to its last 100 lines, which for some are all the media
# library's chatter: what failed, and why, is picked out of the whole log below.
if ! meson test -C "$B" --no-rebuild --no-suite runtime --no-suite startup --print-errorlogs \
    --timeout-multiplier "$TIMEOUT" --num-processes "$(sysctl -n hw.ncpu)"; then
    echo "=== what failed ==="
    grep -E -A6 '^\[  FAILED  \]|: Failure$|^(FAIL|TIMEOUT):|AddressSanitizer|runtime error:|Assertion' \
        "$B/meson-logs/testlog.txt" | grep -v -E '^\[(h264|aac|mov|NULL|swscaler)[^]]*\]' | head -300 || true
    exit 1
fi

# Start to a drawn taskbar (headless, on Mesa's lavapipe: mesa-dri). Said, not yet
# failing the run: a VM's times have to be seen before a limit can hold there.
# Not with the sanitizers, whose build is several times slower.
if [ "$SAN" != --sanitize ]; then
    echo "=== startup time (reported, not failing yet) ==="
    if ! meson test -C "$B" --no-rebuild --suite startup --print-errorlogs; then
        echo "::warning::startup time: over the limit or didn't run (see the log above)"
    fi
    grep -h "start to a drawn taskbar" "$B/meson-logs/testlog.txt" || true
fi
