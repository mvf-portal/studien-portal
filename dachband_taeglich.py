#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut das Dach-Band jeden Werktag neu und liefert es aus.

WARUM
-----
Das Band unter der Suche auf wissen.m-vf.de traegt dreizehn Zahlen. Drei
davon fuehrt der taegliche Lauf auf GitHub nach (neue Arbeiten, offene
Ausschreibungen, Zulassungsverfahren), die uebrigen zehn kommen aus
Bestaenden, die es nur auf diesem Rechner gibt. Sie altern also, bis
jemand hier `dachband.py` aufruft, und das tut niemand von allein.

Am 03.12.2026 stand im Band noch der Stand vom 2. November: 6.877
Hub-Studien, wo es 9.254 waren. Das Standdatum sagte die Wahrheit
darueber, aber ehrlich ist nicht aktuell. Peter am 05.12.2026, auf die
Frage, ob die Kette taeglich mitlaufen soll: "Ja, einbauen."

DIE KETTE
---------
    py suchindex.py     liest die 20 Hub-Klone  -> daten/suchindex-hubs.json
    py fachbestand.py   zaehlt 13 Saeulen       -> daten/fachbestand.json
    py dachband.py      setzt das Band ein      -> ../versorgungsforschung-portal/index.html

Nichts davon ruft etwas ab oder kostet etwas. Alle drei lesen Dateien auf
diesem Rechner. Die Klone muessen vorher auf Stand sein, dafuer sorgt
knowledge-hubs/scripts/klon_wache.py --nachziehen in der Morgenmeldung.
Deshalb laeuft dieses Skript NACH der Klon-Wache.

⚠ GEPUSHT WIRD NUR, WENN DIE WACHE ES ERLAUBT
---------------------------------------------
Am 01.12.2026 hat ein Neuschreiben der index.html den ganzen Bandblock
entfernt, 98 insertions gegen 95 deletions, und niemand sah es.
`teile/band_umfeld_pruefen.py` nimmt deshalb vor dem Bau einen SHA-256
ueber alles ausserhalb der beiden Marken und vergleicht ihn danach. Nur
wenn dort kein Byte anders ist, wird committet und gepusht, und nur die
beiden Dateien, die zum Band gehoeren. Sonst bleibt alles liegen und
dieses Skript gibt 1 zurueck, damit es in der Morgenmeldung steht.

Aufruf:
    py dachband_taeglich.py           bauen, pruefen, committen, pushen
    py dachband_taeglich.py --probe   bauen und pruefen, nichts ausliefern
"""
from __future__ import annotations

import pathlib
import subprocess
import sys

HIER = pathlib.Path(__file__).resolve().parent
PORTAL = HIER.parent / "versorgungsforschung-portal"
WACHE = HIER / "teile" / "band_umfeld_pruefen.py"
# Die beiden Dateien, die dachband.py schreibt. ⚠ NIE git add -A: Der
# Arbeitsbaum des Portals traegt staendig fremde und unversionierte
# Dateien, und das Repo ist oeffentlich.
DATEIEN = ["index.html", "teile-dach-band.html"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def lauf(befehl: list[str], wo: pathlib.Path, grenze: int = 1800):
    return subprocess.run(befehl, cwd=str(wo), capture_output=True,
                          text=True, encoding="utf-8", errors="replace",
                          timeout=grenze)


def schritt(name: str, befehl: list[str], wo: pathlib.Path) -> str | None:
    """Fuehrt einen Schritt aus. Gibt None zurueck, wenn er trug."""
    r = lauf(befehl, wo)
    if r.returncode == 0:
        return None
    letzte = (r.stderr or r.stdout).strip().splitlines()
    return "%s gescheitert: %s" % (
        name, letzte[-1][:140] if letzte else "ohne Meldung")


def git(*args, grenze: int = 600):
    return lauf(["git"] + list(args), PORTAL, grenze)


def main() -> int:
    probe = "--probe" in sys.argv
    print("Dach-Band, Kette vom Rechner")

    if not PORTAL.exists():
        print("ABBRUCH: %s fehlt." % PORTAL)
        return 1

    # ⚠ ERST HOLEN. Der Lauf auf GitHub hat heute frueh drei Zahlen
    # nachgefuehrt und gepusht. Ohne Holen waere unser Commit kein
    # Fast-Forward, und der Push schlaegt fehl, nachdem das Band schon
    # geschrieben ist.
    eigene = [z for z in git("status", "--porcelain").stdout.splitlines()
              if z.strip() and not z.startswith("??")
              and z[3:].strip() not in DATEIEN]
    if eigene:
        print("   -- nicht geholt, %d fremde Aenderung(en) im Portal"
              % len(eigene))
    else:
        r = git("pull", "--ff-only")
        print("   %s Portal geholt" % ("ok" if r.returncode == 0 else "!!"))
        if r.returncode != 0:
            print("      %s" % (r.stderr or r.stdout).strip()[:140])

    fehler = schritt("Fingerabdruck", ["py", str(WACHE), "--vorher"], HIER)
    if fehler:
        print("   !! " + fehler)
        return 1
    print("   ok Fingerabdruck genommen")

    for name, datei in (("Suchindex", "suchindex.py"),
                        ("Fachbestand", "fachbestand.py"),
                        ("Band", "dachband.py")):
        fehler = schritt(name, ["py", str(HIER / datei)], HIER)
        if fehler:
            print("   !! " + fehler)
            print("ABBRUCH: Die Kette ist stehen geblieben. Was bis hierher "
                  "geschrieben wurde, ist NICHT ausgeliefert.")
            return 1
        print("   ok %s gebaut" % name)

    r = lauf(["py", str(WACHE), "--nachher", "--unveraendert-ok"],
             HIER)
    for zeile in r.stdout.strip().splitlines():
        print("   " + zeile)
    if r.returncode != 0:
        # Die Wache meldet auch, wenn das Band UNVERAENDERT blieb. Das ist
        # kein Schaden, nur nichts zu tun, und es darf den Lauf nicht rot
        # faerben. Alles andere schon.
        if "hat nichts getan" in r.stdout:
            # ⚠ HIER NICHT ZURUECKKEHREN. "Nichts getan" heisst nur, dass
            # sich das Band in DIESEM Lauf nicht geaendert hat. Es kann
            # trotzdem eine geschriebene, aber nicht ausgelieferte
            # Aenderung von gestern im Klon liegen, und die holt kein
            # spaeterer Lauf mehr nach: Er faende die Datei ja schon so
            # vor. Was auszuliefern ist, sagt git status weiter unten.
            print("   (die Zahlen haben sich seit dem letzten Bau nicht "
                  "geaendert)")
        else:
            print("ABBRUCH: Die Wache hat angeschlagen. NICHTS wird "
                  "ausgeliefert, die Datei bleibt wie sie ist.")
            return 1

    if probe:
        print("(--probe: gebaut und geprueft, nichts ausgeliefert)")
        return 0

    geaendert = [z[3:].strip() for z in
                 git("status", "--porcelain").stdout.splitlines()
                 if z.strip() and not z.startswith("??")]
    zu_tun = [d for d in DATEIEN if d in geaendert]
    if not zu_tun:
        print("Nichts zu committen.")
        return 0

    r = git("add", *zu_tun)
    if r.returncode != 0:
        print("ABBRUCH: git add gescheitert.")
        return 1
    r = git("commit", "-m",
            "Dach-Band nachgezogen (Kette vom Rechner)\n\n"
            "Die zehn Zahlen, die nur lokal gebaut werden koennen, auf den\n"
            "heutigen Stand. Gegengeprueft mit\n"
            "vf-landkarte/teile/band_umfeld_pruefen.py: ausserhalb der\n"
            "beiden Marken kein Byte geaendert.\n\n"
            "Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>")
    if r.returncode != 0:
        print("ABBRUCH: git commit gescheitert: %s"
              % (r.stderr or r.stdout).strip()[:140])
        return 1
    print("   ok committet: %s" % ", ".join(zu_tun))

    r = git("push", "origin", "main")
    if r.returncode != 0:
        print("   !! Push gescheitert: %s"
              % (r.stderr or r.stdout).strip()[:140])
        print("Der Commit liegt im Portal-Klon und ist NICHT ausgeliefert.")
        return 1
    print("   ok gepusht, das Band ist in wenigen Minuten ausgeliefert.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
