# -*- coding: utf-8 -*-
"""Wie viele Knowledge-Hubs es gibt. Gerechnet, nicht eingetippt.

    py hubzahl.py              die Zahlen nennen
    py hubzahl.py --gegentest  beweisen, dass die Waechter greifen

WARUM ES DIESE DATEI GIBT
-------------------------
Am 22.12.2026 standen auf den ausgelieferten Seiten drei verschiedene
Hubzahlen nebeneinander, und keine stimmte mehr:

    wissen.m-vf.de, Dach-Band      "die anderen vierzehn Hubs"
    studien.m-vf.de, jede Seite    "Studien der 15 Knowledge-Hubs"
    studien.m-vf.de, Traegerteil   "Die 15 Knowledge-Hubs"

Gezaehlt waren an dem Tag 22. Die Zahl war bei jedem Satz richtig, als
er geschrieben wurde, und ist danach still veraltet, weil sie als Wort
im Text stand und nicht als Messung.

DIE QUELLE
----------
Ein Hub ist ein Ordner unter Claude-Daten mit einer portal.json. Das ist
dieselbe Datei, aus der die Portal-Vorlage {{SLUG}} und {{HUB}} setzt und
aus der mvf-datenschaubild die Grafikbaender benennt. Wer einen Hub
anlegt, legt sie an. Wer sie nicht anlegt, hat keinen Hub.

⚠ KEINE ZWEITE LISTE. In hubbezug.py steht eine von Hand gepflegte
Aufzaehlung PORTALE mit Anzeigenamen. Sie ist dort noetig, weil die
Namen irgendwoher kommen muessen, aber sie ist NICHT die Quelle fuer die
Anzahl: Am 22.12.2026 fehlten ihr landmark-portal und schlaf-portal, und
beide waren seit Wochen live.
"""
from __future__ import annotations

import json
import pathlib
import sys

HIER = pathlib.Path(__file__).resolve().parent
HUBS = HIER.parent                      # ...\Claude-Daten

# Der Ordner dieses einen Hubs, der die Landkarte traegt. Er zaehlt bei
# "alle Hubs" mit und bei "die anderen" nicht.
EIGENER = "versorgungsforschung-portal"

# Unter dieser Zahl stimmt die Quelle nicht, und wir rechnen nicht
# weiter. Am 22.12.2026 waren es 22. Ein Lauf auf einem Rechner ohne die
# Hub-Ordner faende null und schriebe "die anderen 0 Hubs" auf die
# Startseite, ohne dass jemand etwas merkt.
MINDESTENS = 15


def ordner() -> list:
    """Die Hub-Ordner, nach Namen sortiert."""
    raus = []
    for p in sorted(HUBS.glob("*/portal.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if d.get("SLUG"):
            raus.append(p.parent.name)
    return raus


def pruefen(namen: list) -> list:
    """Waechter. Gibt die Liste zurueck oder bricht ab."""
    if len(namen) < MINDESTENS:
        raise SystemExit(
            "ABBRUCH: nur %d Hub-Ordner mit portal.json gefunden "
            "(mindestens %d erwartet) unter %s.\n"
            "  Entweder fehlen die Ordner, oder die Quelle hat sich "
            "geaendert. Es wird KEINE Zahl geschrieben."
            % (len(namen), MINDESTENS, HUBS))
    if EIGENER not in namen:
        raise SystemExit(
            "ABBRUCH: %s ist nicht unter den gefundenen Hubs.\n"
            "  Dann stimmt auch 'die anderen Hubs' nicht." % EIGENER)
    return namen


def alle() -> int:
    """Alle Knowledge-Hubs, den Versorgungsforschungs-Hub eingerechnet."""
    return len(pruefen(ordner()))


def andere() -> int:
    """Die Hubs neben dem Versorgungsforschungs-Hub."""
    return alle() - 1


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--gegentest" in sys.argv:
        return gegentest()
    namen = pruefen(ordner())
    print("Knowledge-Hubs mit portal.json: %d" % len(namen))
    print("Davon neben %s:                 %d" % (EIGENER, len(namen) - 1))
    for n in namen:
        print("   %s%s" % (n, "   <- der eigene" if n == EIGENER else ""))
    return 0


def gegentest() -> int:
    """Greifen die Waechter, oder nicken sie alles durch?"""
    print("GEGENTEST hubzahl.py")
    ok = True

    faelle = [
        ([], "leere Liste"),
        (["adipositas-portal"], "ein einziger Hub"),
        (["a-portal"] * (MINDESTENS - 1), "einer zu wenig"),
    ]
    for liste, was in faelle:
        try:
            pruefen(list(liste))
            gut = False
        except SystemExit:
            gut = True
        ok = ok and gut
        print("   %s %s wird abgewiesen" % ("ok " if gut else "FEHLER", was))

    # Genug Ordner, aber der eigene fehlt: muss ebenfalls abbrechen.
    ohne = ["x%d-portal" % i for i in range(MINDESTENS + 3)]
    try:
        pruefen(ohne)
        gut = False
    except SystemExit:
        gut = True
    ok = ok and gut
    print("   %s genug Ordner, aber ohne %s, wird abgewiesen"
          % ("ok " if gut else "FEHLER", EIGENER))

    # Und der gute Fall muss durchgehen, sonst waere der Waechter nur
    # ein Nein-Sager.
    gut_liste = ohne[:-1] + [EIGENER]
    try:
        pruefen(list(gut_liste))
        gut = True
    except SystemExit:
        gut = False
    ok = ok and gut
    print("   %s eine vollstaendige Liste geht durch"
          % ("ok " if gut else "FEHLER"))

    # Die echte Quelle muss eine Zahl liefern, nicht nur die erfundenen.
    try:
        n = alle()
        gut = n >= MINDESTENS
    except SystemExit:
        n, gut = 0, False
    ok = ok and gut
    print("   %s die echte Quelle liefert %d Hubs"
          % ("ok " if gut else "FEHLER", n))

    print("\n" + ("Gegentest bestanden." if ok else "GEGENTEST GESCHEITERT."))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
