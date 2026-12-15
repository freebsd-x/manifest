#!/bin/sh
# What the screen reader says in each app: starts every installed app in a
# compositor of its own with no screen (never the live desktop), turns the
# screen reader on with its speech written to a file, presses Tab 25 times,
# and prints what was said at each stop.
#
#   sh audit.sh [PREFIX] [OUTDIR] [App ...]
#   sh audit.sh /usr/local /tmp/a11y              every app
#   sh audit.sh /usr/local /tmp/a11y Maps Notes   only these
#
# Each app gets OUTDIR/<App>.reader. Read it for: controls named after
# something else, controls with no name, and how few stops Tab reaches.
set -u
PREFIX=${1:-/usr/local}
OUT=${2:-/tmp/fbx-a11y-audit}
[ $# -ge 2 ] && shift 2 || shift $#
HERE=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"

apps="$*"
[ -n "$apps" ] || apps=$(cd "$PREFIX/share/freebsdx/apps" && ls -d *.xapp | sed 's/\.xapp$//')

for app in $apps; do
    m="$PREFIX/share/freebsdx/apps/$app.xapp/manifest.json"
    [ -f "$m" ] || { echo "$app: no manifest"; continue; }
    exe=$(sed -n 's/.*"executable": *"\([^"]*\)".*/\1/p' "$m"); exe=$(basename "$exe")
    [ -x "$PREFIX/bin/$exe" ] || exe=${exe}_app
    [ -x "$PREFIX/bin/$exe" ] || { echo "$app: no binary"; continue; }

    home="$OUT/home-$app"; rm -rf "$home"; mkdir -p "$home/.config/freebsd-x"
    echo 'a11y.screen_reader=1' > "$home/.config/freebsd-x/config"
    sock="$OUT/$app.sock"; log="$OUT/$app.reader"; rm -f "$sock"; : > "$log"

    HOME=$home XBUS_SOCKET=$sock FBX_READER_LOG=$log \
        "$PREFIX/bin/freebsdx" --headless --headless-size=1280x800 > "$OUT/$app.compositor.log" 2>&1 &
    comp=$!
    i=0; while [ ! -S "$sock" ] && [ $i -lt 60 ]; do sleep 0.5; i=$((i + 1)); done
    [ -S "$sock" ] || { echo "$app: the compositor didn't start (see $app.compositor.log)"; kill $comp 2>/dev/null; continue; }
    echo '--- start' >> "$log"
    HOME=$home XBUS_SOCKET=$sock "$PREFIX/bin/$exe" > "$OUT/$app.app.log" 2>&1 &
    pid=$!
    sleep 5
    python3 -I "$HERE/tab.py" "$sock" 25 "$log"
    kill $pid $comp 2>/dev/null; sleep 1; kill -9 $pid $comp 2>/dev/null

    echo "== $app"
    grep -v '^--- start' "$log" | tr '\n' '|' | sed 's/--- tab [0-9]*|/ /g; s/|$//'
    echo
done
