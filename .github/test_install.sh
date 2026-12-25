#!/usr/bin/env bash
# Tries install.sh with a ready-made archive and a pretend GitHub: install, start the app, update, damaged download,
# uninstall. Everything happens in a temporary home folder.
#   bash test_install.sh install.sh ResidentEvilHDRemasterRandomizer-v<x>-linux.tar.gz
set -euo pipefail
INSTALL="$(realpath "$1")"
ARCHIVE="$(realpath "$2")"
APP="Resident Evil HD Remaster Randomizer"
T="$(mktemp -d)"
XVFB="" PID=""
stop() { [ -z "$PID" ] || kill "$PID" 2>/dev/null || true; [ -z "$XVFB" ] || kill "$XVFB" 2>/dev/null || true; rm -rf -- "$T"; }
trap stop EXIT
ok()   { printf 'ok    %s\n' "$*"; }
fail() { printf 'FAIL  %s\n' "$*"; if [ -f "$T/log" ]; then tail -n 30 "$T/log"; fi; exit 1; }

unset XDG_DATA_HOME XDG_CONFIG_HOME XDG_CACHE_HOME
export HOME="$T/home" RANDOMIZER_SANS_MAJ=1
DEST="$HOME/.local/share/re-hd-randomizer-linux"
ENTRY="$HOME/.local/share/applications/re-hd-randomizer-linux.desktop"
mkdir -p "$HOME" "$T/bin"
cp "$ARCHIVE" "$T/archive"
SHA="$(sha256sum "$ARCHIVE" | cut -d' ' -f1)"
cat > "$T/release.json" <<EOF
{"assets": [{"digest": "sha256:$SHA",
  "browser_download_url": "https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/releases/download/v1/${ARCHIVE##*/}"}]}
EOF
# pretend curl: the release list, then the archive; anything else is refused
cat > "$T/bin/curl" <<EOF
#!/usr/bin/env bash
while [ \$# -gt 0 ]; do case "\$1" in -o) out="\$2"; shift ;; http*) url="\$1" ;; esac; shift; done
case "\$url" in
    */releases/latest) cp "$T/release.json" "\$out"; printf 200 ;;
    *-linux.tar.gz) cp "$T/archive" "\$out" ;;
    *) exit 22 ;;
esac
EOF
chmod +x "$T/bin/curl"
installer() { PATH="$T/bin:$PATH" bash "$INSTALL" "$@" > "$T/log" 2>&1; }

installer || fail "install"
[ -x "$DEST/$APP" ] && [ -s "$DEST/icon.png" ] && grep -qF "Exec=\"$DEST/$APP\"" "$ENTRY" || fail "installed files"
ok "install"

if [ -z "${DISPLAY:-}" ]; then
    Xvfb :77 -screen 0 1280x800x24 >/dev/null 2>&1 & XVFB=$!
    export DISPLAY=:77
    sleep 2
fi
"$DEST/$APP" > "$T/log" 2>&1 & PID=$!
seen="" windows=""
for _ in $(seq 40); do
    sleep 1
    kill -0 "$PID" 2>/dev/null || fail "the app stopped by itself"
    windows="$(xwininfo -root -tree 2>&1 || true)"
    case "$windows" in *"$APP v"*) seen=1; break ;; esac
done
[ -n "$seen" ] || { printf '%s\n' "$windows" >> "$T/log"; fail "no window after 40 seconds"; }
sleep 3
kill -0 "$PID" 2>/dev/null || fail "the app stopped after opening"
! grep -q Traceback "$T/log" || fail "error in the app"
kill "$PID"; wait "$PID" 2>/dev/null || true; PID=""
ok "start"

mkdir -p "$DEST/seeds"; echo mine > "$DEST/seeds/seed_1.json"
echo old > "$DEST/$APP"
installer || fail "update"
[ "$(wc -c < "$DEST/$APP")" -gt 1000000 ] && [ "$(cat "$DEST/seeds/seed_1.json")" = mine ] || fail "update result"
ok "update"

before="$(sha256sum "$DEST/$APP")"
printf x >> "$T/archive"
if installer; then fail "a damaged download was accepted"; fi
[ "$(sha256sum "$DEST/$APP")" = "$before" ] || fail "a damaged download changed the app"
ok "damaged download refused"

installer --uninstall || fail "uninstall"
[ ! -e "$DEST/$APP" ] && [ ! -e "$ENTRY" ] && [ -f "$DEST/seeds/seed_1.json" ] || fail "uninstall result"
ok "uninstall (seeds kept)"
