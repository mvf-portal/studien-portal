# -*- coding: utf-8 -*-
"""Beweist, dass ein Bandlauf nur das Band angefasst hat.

WARUM
-----
Am 01.12.2026 hat Commit 52f0e52 den ganzen Bandblock entfernt, weil die
index.html neu geschrieben statt gepatcht wurde. 98 insertions gegen 95
deletions bei einer Aenderung von zwei Woertern waren der Hinweis, den
niemand gelesen hat. Die Lehre: Wer in diese Datei schreibt, muss
HINTERHER belegen, dass er nur die eine Stelle getroffen hat.

`dachband.einsetzen()` ersetzt per Index und kann anderes gar nicht
treffen. Das ist eine Zusicherung des Codes, kein Messwert. Dieses
Skript macht daraus einen Messwert.

WIE
---
    py teile/band_umfeld_pruefen.py --vorher   Fingerabdruck nehmen
    py dachband.py                             Band schreiben
    py teile/band_umfeld_pruefen.py --nachher  vergleichen

Verglichen wird, was VOR und NACH den beiden Marken steht, byte-genau.
Darin liegen alle Rubriken, die Quellen und die Methoden-Rubrik vom
02.12.2026. Aendert sich dort ein Byte, war es nicht das Band.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

HIER = pathlib.Path(__file__).resolve().parent.parent
ZIEL = HIER.parent / "versorgungsforschung-portal" / "index.html"
MERK = HIER / "teile" / "band_umfeld.json"

ANFANG = "__DACH_BAND_ANFANG__"
ENDE = "__DACH_BAND_ENDE__"


def js_laenge(t, name):
    """Die Laenge eines JS-Arrays, vom echten Parser gezaehlt.

    ⚠ ZAEHLEN AM TEXT TRIFFT IMMER WIEDER DIESELBE FALLE. Der erste
    Zaehler suchte u:"http und kam auf 89 statt 90, weil eine Adresse in
    einfachen Anfuehrungszeichen steht. Die naechste Gestalt derselben
    Falle ist ein Leerzeichen nach dem Doppelpunkt, ein Umbruch mitten
    im Eintrag oder ein maskiertes Zeichen. Im geparsten Objekt gibt es
    nichts davon.

    cscript //E:JScript liegt auf jedem Windows, Node liegt hier nicht.
    Gibt None zurueck, wenn der Parser nicht zu haben ist. Der Aufrufer
    SAGT das dann, statt still am Text zu zaehlen.
    """
    i = t.find("const %s = [" % name)
    if i < 0:
        return None
    i = t.index("[", i)
    tiefe, j = 0, i
    for j in range(i, len(t)):
        if t[j] == "[":
            tiefe += 1
        elif t[j] == "]":
            tiefe -= 1
            if tiefe == 0:
                break
    else:
        return None
    p = pathlib.Path(__file__).resolve().parent / ("_%s.js" % name.lower())
    # ⚠ NICHT A.length. Beide Arrays enden auf "},\n];", und JScript
    # zaehlt dieses letzte Komma als weiteres, leeres Element: 12 statt 11
    # und 91 statt 90. Gezaehlt werden darum die besetzten Plaetze.
    p.write_text("var A = %s;\n"
                 "var n = 0;\n"
                 "for (var k = 0; k < A.length; k++) { if (A[k]) { n++; } }\n"
                 "WScript.Echo(n);\n" % t[i:j + 1],
                 encoding="utf-8")
    try:
        r = subprocess.run(["cscript", "//nologo", "//E:JScript", str(p)],
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    finally:
        p.unlink(missing_ok=True)
    if r.returncode != 0:
        return None
    try:
        return int(r.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return None


def messen():
    t = ZIEL.read_text(encoding="utf-8")
    if t.count(ANFANG) != 1 or t.count(ENDE) != 1:
        raise SystemExit(
            "ABBRUCH: Die Marken stehen nicht genau einmal in index.html "
            "(%d / %d)." % (t.count(ANFANG), t.count(ENDE)))
    i = t.index(ANFANG)
    j = t.index(ENDE) + len(ENDE)
    vor, nach = t[:i], t[j:]
    return {
        "umfeld": hashlib.sha256((vor + nach).encode("utf-8")).hexdigest(),
        "vor_zeichen": len(vor),
        "nach_zeichen": len(nach),
        # Kennzahlen, die der Vergleich nennen kann, wenn der Fingerabdruck
        # abweicht. Sie sagen dann, WAS sich verschoben hat.
        # Erst der Parser, dann der Text. Welcher Weg genommen wurde,
        # steht in "gezaehlt" und wird gemeldet.
        "rubriken": (js_laenge(t, "CATS")
                     or len(re.findall(r'num:\s*"\d\d"', vor + nach))),
        "gezaehlt": ("Parser" if js_laenge(t, "CATS") else "Text"),
        # ⚠ BEIDE ANFUEHRUNGSZEICHEN. Der erste Zaehler suchte nur
        # u:"http und kam auf 89 statt 90. Die DOAJ-Quelle steht mit
        # einfachen, weil ihre Adresse selbst doppelte enthaelt (%22).
        "quellen": (js_laenge(t, "DB")
                    or len(re.findall(r"""u:['\"]http""", vor + nach))),
        "methoden": (vor + nach).count('name:"Methoden & Berichtsstandards"'),
        "adressen": {a: (vor + nach).count(a) for a in (
            "publications-318",
            "iqwig.de/methoden/methodenpapier/",
            "g-ba.de/themen/methodenbewertung/")},
        # Und die Zahlen IM Band, damit der Lauf auch etwas bewirkt hat.
        "bandzahlen": re.findall(r"<li><b>([0-9.?]+)</b>", t[i:j]),
        "summe": re.findall(r'mvf-dach-summe">([0-9.]+)', t[i:j]),
        "stand": re.findall(r"Stand \d{1,2}\. \w+ \d{4}", t[i:j]),
    }


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if "--vorher" in sys.argv:
        m = messen()
        MERK.write_text(json.dumps(m, ensure_ascii=False, indent=1),
                        encoding="utf-8")
        print("Fingerabdruck genommen: %s" % m["umfeld"][:16])
        print("   %d Rubriken, %d Quellen, Methoden-Rubrik %dmal "
              "(%s gezaehlt)"
              % (m["rubriken"], m["quellen"], m["methoden"],
                 m["gezaehlt"]))
        if m["gezaehlt"] != "Parser":
            print("   ⚠ Am TEXT gezaehlt, der JS-Parser war nicht zu "
                  "haben. Die Zahlen koennen an Anfuehrungszeichen oder "
                  "Umbruechen vorbeizaehlen.")
        print("   Band: Summe %s, %s" % (m["summe"], m["stand"]))
        return 0

    if "--nachher" not in sys.argv:
        raise SystemExit("ABBRUCH: --vorher oder --nachher angeben.")
    if not MERK.exists():
        raise SystemExit("ABBRUCH: Kein Fingerabdruck da. Erst --vorher.")

    alt = json.loads(MERK.read_text(encoding="utf-8"))
    neu = messen()
    fehler = []

    if alt["umfeld"] != neu["umfeld"]:
        fehler.append(
            "Ausserhalb der Marken hat sich etwas geaendert.\n"
            "       vorher %d + %d Zeichen, nachher %d + %d"
            % (alt["vor_zeichen"], alt["nach_zeichen"],
               neu["vor_zeichen"], neu["nach_zeichen"]))
        for k in ("rubriken", "quellen", "methoden"):
            if alt[k] != neu[k]:
                fehler.append("   %s: %s -> %s" % (k, alt[k], neu[k]))
        for a, n in alt["adressen"].items():
            if neu["adressen"].get(a) != n:
                fehler.append("   Adresse %s: %s -> %s"
                              % (a, n, neu["adressen"].get(a)))
    else:
        print("ok  Ausserhalb der Marken kein Byte geaendert")
        print("    %d Rubriken, %d Quellen, Methoden-Rubrik %dmal, "
              "drei Adressen je %s"
              % (neu["rubriken"], neu["quellen"], neu["methoden"],
                 "/".join(str(v) for v in neu["adressen"].values())))

    if "?" in "".join(neu["bandzahlen"]):
        fehler.append("Eine Bandzahl steht als ? da, eine Quelle fehlte.")

    if neu["bandzahlen"] == alt["bandzahlen"] and neu["stand"] == alt["stand"]:
        # ⚠ NUR DIESER EINE PUNKT wird mit --unveraendert-ok zum Hinweis.
        # Im taeglichen Lauf entscheidet git status, ob es etwas
        # auszuliefern gibt, nicht diese Zeile. Ein rotes Wort, das jeden
        # Morgen ohne Grund dasteht, nimmt dem echten die Wirkung.
        if "--unveraendert-ok" in sys.argv:
            print("--  Das Band ist unveraendert, es gab nichts zu rechnen.")
        else:
            fehler.append(
                "Das Band ist unveraendert, der Lauf hat nichts getan.")
    else:
        print("ok  Das Band ist neu: Summe %s -> %s, Stand %s -> %s"
              % (alt["summe"], neu["summe"], alt["stand"], neu["stand"]))

    if fehler:
        print("\nGESCHEITERT:")
        for f in fehler:
            print("   " + f)
        return 1
    gleich = (neu["bandzahlen"] == alt["bandzahlen"]
              and neu["stand"] == alt["stand"])
    print("\n" + ("Band unveraendert, Umfeld unberuehrt." if gleich
                  else "Band geschrieben, Umfeld unberuehrt."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
