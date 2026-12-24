#!/usr/bin/env bash
# Everything a new version must pass before it goes out, beside the robot (tools/robot):
#   looks     every screen and sheet at five sizes, every picture in every course, the widgets at every size
#   numbers   readings that must agree, on made-up lives with gaps
#   outside   what happens around the app, and every setting
#   flows     saving, flashcards, reviews, the laptop window
#   monkey    minutes of random tapping, going back, leaving and returning
# "Publish release" runs the parts side by side and publishes nothing unless all pass.
#
#   test/before-release.sh [part ...]     (all parts when none is named; prints only what's wrong; exits 1)
set -uo pipefail
cd "$(dirname "$0")/.."
LOG=${LOG:-$(mktemp -d)}; bad=0
one() { # name, command...
  local n=$1 t=$SECONDS; shift
  if "$@" > "$LOG/$n.txt" 2>&1; then echo "✓ $n ($((SECONDS - t)) s)"; else echo "✗ $n"; grep -v '^ok ' "$LOG/$n.txt" | tail -40; return 1; fi
}
part() {
  case $1 in
    pictures) one pictures node test/looks_pictures.js ;;
    screens-*) PORT=$((8950 + $(printf %s "$1" | cksum | cut -c1-2))) one "$1" node test/looks_screens.js "${1#screens-}" ;;
    numbers) one numbers node test/numbers.js ;;
    outside) one outside node test/outside.js ;;
    flows) one flows python3 test/e2e_audit.py ;;
    monkey) one monkey node test/monkey.js ;;
    laptop) one laptop python3 test/e2e_laptop.py ;;
    widgets) one widgets tools/widget-shots/shots.sh ;;
    *) echo "no such part: $1"; return 1 ;;
  esac
}
[ $# -gt 0 ] || set -- pictures numbers outside flows laptop monkey screens-phone screens-big screens-small screens-side screens-laptop widgets
for p in "$@"; do part "$p" || bad=1; done
[ $bad = 0 ] && echo "ready to release" || echo "not ready: see above"
exit $bad
