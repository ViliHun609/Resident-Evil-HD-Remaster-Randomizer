"""Tries the Windows app on a real Windows: every page in the three languages, a DLL and a seed installed in a pretend
game folder, then the finished .exe. No game needed. Pictures and the result go to the output folder.
    python .github/test_windows.py pages <output folder>
    python .github/test_windows.py exe <the .exe> <output folder>
    python .github/test_windows.py online <output folder>       (removes a certificate: only on GitHub's computers)
"""
import os
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
failures = []


def check(name, good):
    print(("ok    " if good else "FAIL  ") + name, flush=True)
    if not good:
        failures.append(name)
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::error::Windows test: {name}", flush=True)


def picture(path):
    if sys.platform == "win32":
        from PIL import ImageGrab
        ImageGrab.grab().save(path)


def pages(out):
    home = Path(tempfile.mkdtemp())
    for name in ("APPDATA", "LOCALAPPDATA", "HOME", "USERPROFILE", "XDG_CONFIG_HOME"):
        os.environ[name] = str(home)
    os.environ["RANDOMIZER_SANS_MAJ"] = "1"
    game = home / "Résident Evil ゲーム"                     # accents and Japanese in the path, on purpose
    game.mkdir()
    (game / "bhd.exe").write_bytes(b"x")
    sys.path.insert(0, str(ROOT / "Randomizer"))
    os.chdir(ROOT)
    from appli import fenetre, seeds_gardees, systeme
    check("preferences stay in the temporary folder", str(systeme.dossier_preferences()).startswith(str(home)))
    check("the game is not seen as running", not systeme.jeu_lance())
    systeme.trouver_jeu = lambda *a, **k: str(game)
    systeme.version_ok = lambda _: True
    systeme.installer_dll(game)
    check("DLL installed", systeme.est_notre_dll(game / "xinput1_4.dll"))
    import generateur_seed
    generateur_seed.produire(4242, True, str(ROOT / "donnees_randomizer_RE1.xlsx"), str(home), installer=True,
                             dossier_jeu=str(game), personnage="Jill", difficulte="Normal", langue="en",
                             cles_aleatoires=True, enigmes_aleatoires=True, dire=lambda *a: None)
    check("seed installed", (game / "randomizer_seed.lua").exists())
    fenetre.Application._demander_discord = lambda *a: None
    errors = []
    app = fenetre.Application()
    app.report_callback_exception = lambda *e: errors.append("".join(traceback.format_exception(*e)))

    def wait(seconds):
        app.after(int(seconds * 1000), app.quit)
        app.mainloop()
    wait(4)
    check("game, DLL and seed recognised", app.etat.trouve and app.etat.dll == "ok" and bool(app.etat.seed))
    check("texts of the in-game menu written", (game / "randomizer_interface_textes.txt").exists())
    for number, language in ((1, "en"), (2, "ja"), (3, "zh")):
        app.changer_langue(number)
        wait(1)
        for page in fenetre.PAGES:
            errors.clear()
            app.afficher(page)
            wait(1.2)
            check(f"{language}: {page}", not errors and app.page == page)
            print("".join(errors), end="")
            picture(out / f"{language}_{page}.png")
    app.destroy()


def exe(program, out):
    home = Path(tempfile.mkdtemp())
    env = dict(os.environ, APPDATA=str(home), LOCALAPPDATA=str(home), RANDOMIZER_SANS_MAJ="1")
    process = subprocess.Popen([str(program)], env=env)
    titles = ""
    for _ in range(60):
        time.sleep(1)
        titles = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Process | % MainWindowTitle"],
                                capture_output=True, text=True, errors="replace").stdout
        if "Randomizer v" in titles:
            break
    check("the .exe opens its window", "Randomizer v" in titles)
    time.sleep(5)
    picture(out / "exe.png")
    check("the .exe keeps running", process.poll() is None)
    subprocess.run(["taskkill", "/f", "/t", "/pid", str(process.pid)], capture_output=True)


def online(_):
    """A recent Windows does not have the certificate of GitHub and archipelago.gg until its own tools ask for it."""
    if not os.environ.get("GITHUB_ACTIONS"):
        sys.exit("only on GitHub's computers: it removes a certificate from Windows")
    import socket
    import ssl
    sys.path.insert(0, str(ROOT / "Randomizer"))
    import mise_a_jour

    def forget():
        for name in ("ISRG Root X1", "ISRG Root X2", "Root YE", "Root YR"):
            for store in ("Root", "AuthRoot", "CA"):
                subprocess.run(["certutil", "-delstore", store, name], capture_output=True)
                subprocess.run(["certutil", "-user", "-delstore", store, name], capture_output=True)
        mise_a_jour._contexte = None

    def refused(host):
        try:
            with socket.create_connection((host, 443), 10) as s:
                ssl.create_default_context().wrap_socket(s, server_hostname=host).close()
            return False
        except ssl.SSLCertVerificationError:
            return True
    forget()
    check("without its certificate, Python refuses archipelago.gg", refused("archipelago.gg"))
    check("Windows fetches it", mise_a_jour.certificat_windows("archipelago.gg") and not refused("archipelago.gg"))
    forget()
    check("the update check gets an answer", mise_a_jour.chercher_tout("2026.1.1") is not None)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    folder = Path(sys.argv[-1]).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    try:
        if sys.argv[1] == "exe":
            exe(Path(sys.argv[2]).resolve(), folder)
        else:
            {"pages": pages, "online": online}[sys.argv[1]](folder)
    except Exception:
        traceback.print_exc()
        check("the test ran to its end", False)
    print(f"{len(failures)} failed")
    os._exit(bool(failures))
