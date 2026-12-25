#!/usr/bin/env bash
# Installs Resident Evil HD Remaster Randomizer – Linux Edition for the current user (no root, no AUR).
#   bash install.sh               newest release, or a build from source while there is no release
#   bash install.sh --source      always build from source
#   bash install.sh --uninstall   remove the app (seeds and settings are kept)
set -euo pipefail

REPO="ViliHun609/Resident-Evil-HD-Remaster-Randomizer"
APP="Resident Evil HD Remaster Randomizer"        # program name: the app's updater looks for it, do not change
DATA="${XDG_DATA_HOME:-$HOME/.local/share}"
DEST="$DATA/re-hd-randomizer-linux"
DESKTOP="$DATA/applications/re-hd-randomizer-linux.desktop"
TMP=""

say()  { printf '==> %s\n' "$*"; }
warn() { printf 'Warning: %s\n' "$*" >&2; }
die()  { printf 'Error: %s\n' "$*" >&2; exit 1; }
have() { command -v "$1" >/dev/null 2>&1; }
cleanup() { if [ -n "$TMP" ]; then rm -rf -- "$TMP"; fi; }
trap cleanup EXIT

usage() {
    cat <<EOF
Usage: bash install.sh [option]
  (no option)   install or update the app
  --source      build the app from source, even if a release exists
  --uninstall   remove the app (seeds and settings are kept)
  --help        show this help
EOF
}

distro() { (. /etc/os-release 2>/dev/null && printf '%s' "${ID:-}") || true; }

check_system() {
    [ "$(id -u)" -ne 0 ] || die "run this as your normal user, without sudo."
    [ "$(uname -s)" = Linux ] || die "this installer is for Linux only."
    [ "$(uname -m)" = x86_64 ] || die "only 64-bit Intel/AMD computers are supported (this one is $(uname -m))."
    [ "$(distro)" != nixos ] || die "NixOS cannot run this kind of program directly."
    getconf GNU_LIBC_VERSION >/dev/null 2>&1 || die "this distro does not use glibc (Alpine, for example): not supported."
    local tool
    for tool in curl tar sha256sum; do
        have "$tool" || die "'$tool' is missing. Install it with your package manager, then run this again."
    done
}

# Sets ASSET_URL and ASSET_SHA. Returns 1 when the project has no Linux release yet.
find_release() {
    local code line digest=""
    ASSET_URL="" ASSET_SHA=""
    code="$(curl -sSL -o "$TMP/release.json" -w '%{http_code}' \
        "https://api.github.com/repos/$REPO/releases/latest")" || die "cannot reach GitHub. Check your connection."
    case "$code" in
        200) ;;
        404) return 1 ;;
        403|429) die "GitHub is limiting requests from your connection. Try again in an hour." ;;
        *) die "GitHub answered with error $code. Try again later." ;;
    esac
    while IFS= read -r line; do
        case "$line" in
            '"digest"'*) digest="${line#*sha256:}"; digest="${digest%\"}" ;;
            *-linux.tar.gz\") ASSET_URL="https://${line#*https://}"; ASSET_URL="${ASSET_URL%\"}"; ASSET_SHA="$digest"; break ;;
            *) digest="" ;;
        esac
    done < <(grep -oE '"(digest|browser_download_url)": *"[^"]*"' "$TMP/release.json" || true)
    [ -n "$ASSET_URL" ]
}

fetch_release() {
    local need=2.35 glibc
    glibc="$(getconf GNU_LIBC_VERSION | awk '{print $2}')"
    [ "$(printf '%s\n%s\n' "$need" "$glibc" | sort -V | head -n1)" = "$need" ] ||
        die "your distro is too old for the ready-made build (glibc $glibc, $need needed). Try: bash install.sh --source"
    [[ "$ASSET_URL" == "https://github.com/$REPO/releases/download/"* ]] || die "unexpected download address: $ASSET_URL"
    [[ "$ASSET_SHA" =~ ^[0-9a-f]{64}$ ]] || die "GitHub gave no checksum for this release, so it cannot be verified."
    say "Downloading ${ASSET_URL##*/}"
    curl -fL --progress-bar -o "$TMP/app.tar.gz" "$ASSET_URL" || die "the download failed."
    printf '%s  %s\n' "$ASSET_SHA" "$TMP/app.tar.gz" | sha256sum -c --quiet - >/dev/null 2>&1 ||
        die "the download is damaged (wrong SHA-256). Nothing was installed. Try again."
    mkdir "$TMP/release"
    tar -xzf "$TMP/app.tar.gz" -C "$TMP/release"
    PROGRAM="$(find "$TMP/release" -type f -name "$APP" -print -quit)"
    [ -n "$PROGRAM" ] || die "the program is not in the downloaded archive."
    ICON="$(dirname "$PROGRAM")/icon.png"
    [ -f "$ICON" ] || ICON=""
}

missing_tools() {
    have python3 || echo "python3"
    python3 -c 'import tkinter' 2>/dev/null || echo "Tk for Python (tkinter)"
    python3 -c 'import venv, ensurepip' 2>/dev/null || echo "Python venv module"
    have gcc || echo "gcc"
    have objdump || echo "binutils"
    have i686-w64-mingw32-gcc || echo "32-bit MinGW compiler (i686-w64-mingw32-gcc)"
}

install_tools() {
    local missing answer="" cmd=()
    missing="$(missing_tools)"
    [ -n "$missing" ] || return 0
    say "Building from source needs these missing tools:"
    printf '%s\n' "$missing" | sed 's/^/      - /'
    [ "$(distro)" != steamos ] ||
        die "SteamOS keeps its system read-only, so building there is not supported. Wait for a release build."
    if have pacman; then cmd=(sudo pacman -S --needed python tk gcc binutils mingw-w64-gcc)
    elif have apt-get; then
        cmd=(sudo apt-get install python3 python3-venv python3-tk python3-dev gcc binutils gcc-mingw-w64-i686)
    elif have dnf; then cmd=(sudo dnf install python3 python3-tkinter python3-devel gcc binutils mingw32-gcc)
    else die "install them with your package manager, then run this again."
    fi
    printf 'This command installs them:\n    %s\n' "${cmd[*]}"
    # /dev/tty: also works when the script itself comes through a pipe (curl ... | bash)
    { read -r -p "Run it now? [y/N] " answer < /dev/tty; } 2>/dev/null || true
    [[ "$answer" =~ ^[Yy] ]] || die "nothing was installed. Run the command yourself, then run this again."
    "${cmd[@]}"
    missing="$(missing_tools)"
    [ -z "$missing" ] || die "still missing: ${missing//$'\n'/, }"
}

build_source() {
    local here src="$TMP/source"
    install_tools
    mkdir "$src"
    here=""
    if [ -f "${BASH_SOURCE[0]:-}" ]; then here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; fi
    if [ -n "$here" ] && [ -f "$here/Randomizer/construire_linux.sh" ] && [ -f "$here/DLL/compiler.sh" ]; then
        say "Using the source code in $here"
        cp -r "$here/DLL" "$here/Randomizer" "$here/donnees_randomizer_RE1.xlsx" "$src/"
    else
        say "Downloading the source code"
        curl -fL --progress-bar -o "$TMP/source.tar.gz" "https://github.com/$REPO/archive/refs/heads/main.tar.gz" ||
            die "the download failed."
        tar -xzf "$TMP/source.tar.gz" -C "$src" --strip-components=1
    fi
    rm -rf "$src/Randomizer/dist" "$src/DLL/xinput1_4.dll"
    say "Building (this downloads Python packages and can take several minutes)"
    sh "$src/DLL/compiler.sh"
    # temporary HOME: the build's Python environment goes away with the temporary folder
    mkdir "$TMP/home"
    PIP_CACHE_DIR="${XDG_CACHE_HOME:-$HOME/.cache}/pip" HOME="$TMP/home" sh "$src/Randomizer/construire_linux.sh"
    PROGRAM="$src/Randomizer/dist/$APP"
    [ -f "$PROGRAM" ] || die "the build finished without producing the program."
    ICON="$src/Randomizer/icone.png"
}

install_files() {
    mkdir -p "$DEST" "$(dirname "$DESKTOP")"
    # copied next to the old version first, then swapped in one step
    cp "$PROGRAM" "$DEST/.new"
    chmod 755 "$DEST/.new"
    mv -f "$DEST/.new" "$DEST/$APP"
    if [ -n "$ICON" ]; then cp "$ICON" "$DEST/icon.png"; else warn "the icon is missing from the archive."; fi
    cat > "$DESKTOP" <<EOF
[Desktop Entry]
Type=Application
Name=RE HD Remaster Randomizer – Linux Edition
Comment=Item randomizer for Resident Evil HD Remaster
Exec="$DEST/$APP"
Path=$DEST
Icon=$DEST/icon.png
Terminal=false
Categories=Game;
EOF
    if have update-desktop-database; then update-desktop-database "$(dirname "$DESKTOP")" >/dev/null 2>&1 || true; fi
}

uninstall() {
    [ -e "$DEST/$APP" ] || [ -e "$DESKTOP" ] || die "the app is not installed in $DEST."
    rm -f -- "$DEST/$APP" "$DEST/$APP.nouveau" "$DEST/$APP.ancien" "$DEST/.new" "$DEST/icon.png" "$DESKTOP"
    rmdir -- "$DEST" 2>/dev/null || say "Your seeds and other files are kept in $DEST"
    say "The app is removed. Your settings are kept."
    echo "The game folder was not touched. If the randomizer DLL is still installed there, delete"
    echo "xinput1_4.dll from the game folder, and remove the launch option in Steam."
}

main() {
    local mode=auto
    case "${1:-}" in
        "") ;;
        --source) mode=source ;;
        --uninstall) mode=uninstall ;;
        -h|--help) usage; return ;;
        *) usage >&2; die "unknown option: $1" ;;
    esac
    [ "$(id -u)" -ne 0 ] || die "run this as your normal user, without sudo."
    if [ "$mode" = uninstall ]; then uninstall; return; fi
    check_system
    TMP="$(mktemp -d)"
    if [ "$mode" = auto ] && find_release; then
        fetch_release
    else
        [ "$mode" = source ] || say "There is no ready-made Linux release yet: building from source."
        build_source
    fi
    install_files
    say "Installed in $DEST"
    echo "Open \"RE HD Remaster Randomizer – Linux Edition\" from your app menu."
    echo "Then follow the Home page: install the DLL, and copy the launch option into Steam."
}

main "$@"
