# Versorgungsstudien-Landkarte — Baukette und Handbuch

Prototyp vom 30.10.2026. Zeigt, wer in Deutschland welche **Versorgungsstudie**
plant, durchführt, abgebrochen oder abgeschlossen hat — tagesaktuell aus dem
Deutschen Register Klinischer Studien (DRKS), im Design der Knowledge-Hubs und
verknüpft mit dem eigenen Bestand.

Anlass: Die DOG-Forschungslandkarte 2026 leistet das für ein Fach (36
Einrichtungen, 777 Studien, Daten 2021–2023, PDF, Selbstauskunft). Für die
Versorgungsforschung gibt es nichts Vergleichbares — die dafür gebaute
Datenbank `versorgungsforschung-deutschland.de` ist tot (Strato-Parkseite),
das DNVF hat keinen Nachfolger, der Innovationsfonds deckt einen Fördertopf ab.

**Veröffentlicht als Artifact:** https://claude.ai/artifact/VZRDfLa4yBYyQBSohRJHCK
(privat — zum Zeigen muss er über das Teilen-Menü der Seite freigegeben werden).

## Die Kette

> ⚠ **Diese Liste ist der erste Ausbau und nicht mehr vollständig.**
> Die heutige Kette steht unten unter „Listen, Sprungmarken und das
> Eintragen (02.11.2026)“. Dort fehlen `einrichtungen.py`,
> `suchindex.py`, `personen.py` und `seiten.py` nicht, und dort steht
> auch, warum die Kette zweimal laufen muss.

Vier Schritte, in dieser Reihenfolge:

```
py holen.py        # DRKS-Gesamtexport nach daten/drks-export-JJJJ-MM-TT.zip
py hubbezug.py     # PMIDs der 15 Hub-Archive -> DOIs (daten/hub-dois.json)
py bauen.py        # Auswahl, Zuordnung, Verknüpfung (daten/landkarte.json)
py standorte.py    # Profilseiten + daten/standorte.json  (MUSS vor seite.py)
py seite.py        # Vorlage + Daten + Standorte + Leisten -> landkarte.html

py foerderer.py    # eigene Auswertung: wer bezahlt (daten/foerderer.json)
```

`hubbezug.py` muss nur laufen, wenn die Hub-Archive gewachsen sind; sein
Ergebnis wird wiederverwendet und nur um neue PMIDs ergänzt.

### Dateien

| Datei | Zweck |
|---|---|
| `holen.py` | lädt den DRKS-Gesamtexport |
| `hubbezug.py` | Brücke PMID → DOI über NLM-ID-Converter und esummary |
| `zuschnitt.py` | **die Regeln**: was gilt als Versorgungsforschung, welcher Hub |
| `bestandsbezug.py` | Einrichtungsabgleich gegen den Innofonds-Bestand, mit Gegentest |
| `bauen.py` | baut `daten/landkarte.json` samt Auszählungen |
| `vorlage.html` | die ganze Seite: HTML, CSS, JavaScript |
| `seite.py` | setzt Daten, Standortverzeichnis und Leisten ein, schreibt `landkarte.html` |
| `leisten.py` | **EIN Baustein** für Netz- und Fussleiste, von Karte UND Profilseiten benutzt |
| `traegerart.py` | **wer die Forschung trägt** — Hochschule, Behörde, Selbstverwaltung, Kasse, Firma |
| `fachrichtung.py` | welche Wissenschaftsrichtung, nur wo der Name sie nennt (19 %) |
| `foerderer.py` | die Geldgeber mit Anschrift, Schreibweisen zusammengeführt |

**Code gehört nicht in Python-Zeichenketten.** Deshalb liegt die ganze Seite in
`vorlage.html` und `seite.py` ersetzt nur Platzhalter.

## Die Datenquelle

`https://drks.de/search/en/download/all-json` — ZIP, kein Anmelden, keine API.
Am 30.10.2026: 87,8 MB ZIP, 349 MB JSON, **22.737 Datensätze**, Stand = Abruftag.

Tragende Felder: `studyCharacteristic.type` (NON_INTERVENTIONAL 54 %),
`recruitment.status`, `recruitment.institutes[]` (Name, Ort, Art),
`trialContacts[]` (Einrichtung, Ort, Rolle), `ethicsCommittee` (Kommission,
Nummer, Datum, Votum), `studiedHealthConditions` (ICD-10), `trialResults`.

### ⚠ Lizenz — die harte Grenze

**Nur Einträge, die ab 2025 registriert ODER zuletzt aktualisiert wurden, stehen
unter CC BY 4.0.** Das waren 10.046 von 22.737 (44,2 %). Ältere Einträge dürfen
ohne Zustimmung der Rechteinhaber **nicht wiedergegeben** werden — verlinken ist
immer erlaubt. `bauen.py` filtert darauf; wer den Filter entfernt, verletzt die
Nutzungsbedingungen.

Pflichten bei jeder Veröffentlichung: Quelle „DRKS" nennen, **Abrufdatum**
nennen, DRKS-Logo nicht verwenden. Beides steht im Seitenkopf und im Fuß.

**Personenbezug:** `bauen.py` übernimmt aus `trialContacts` nur Einrichtung und
Ort — nie Name, E-Mail, Telefon. Das ist eine bewusste Entscheidung, keine
Lücke; wer das ändert, veröffentlicht Kontaktdaten Dritter.

## Die beiden Heuristiken (und warum sie offenliegen)

Beides steht in `zuschnitt.py`, damit die Seite offenlegen kann, womit sie
zugeordnet hat.

**1. Versorgungsbezug.** Das Register kennt nur interventionell und
nicht-interventionell; beides deckt sich nicht mit Versorgungsforschung (eine
Biomarker-Kohorte ist nicht-interventionell und keine VF, eine
cluster-randomisierte Hausarztstudie ist interventionell und VF). Punktwert auf
Titel und Zusammenfassung, Schwelle 3. Verteilung: Schwelle 3 → 710 Studien,
Schwelle 2 → 1.405, Schwelle 4 → 357.

**2. Hub-Zuordnung.** Primär über die ICD-10-Codes des Datensatzes (die sind
vergeben, nicht geraten), hilfsweise über Stichwörter — und für Hubs, die kein
Krankheitsbild sind (KI, Patientensicherheit, Gesundheitskompetenz, Gender,
Klima), nur über Stichwörter. 68 von 710 Studien (9,6 %) bleiben ohne Hub.

## Die Verknüpfungen zum Bestand

| Verknüpfung | Stand |
|---|---|
| **Knowledge-Hubs** (15) | greift: 642 von 710 Studien, Chip führt zum Hub |
| **Innovationsfonds-Radar** | greift: 486 Studien (68,5 %) an Einrichtungen mit Innofonds-Vorhaben |
| **Netzleiste** aller 16 Seiten | eingebaut, aus `portal-vorlage/netzleiste.html` |
| **Hub-Studienarchive** (DOI) | gebaut, **0 Treffer** — siehe unten |

### Warum der DOI-Abgleich heute null liefert

`hubbezug.py` schlüsselt alle 5.653 PMIDs der 15 Hub-Archive in DOIs um (99,1 %
Trefferquote über zwei Wege) und `bauen.py` gleicht sie gegen die
Ergebnispublikationen im DRKS ab. Ergebnis: **null**. Das ist kein Fehler — der
Gegentest bestätigt, dass der Abgleich funktioniert. Die Hub-Archive stammen zu
**99,8 % aus 2026**, die DRKS-Ergebnispublikationen aus **2022 bis 2024**. Die
Verknüpfung ist auf Zuwachs angelegt: Je länger die Hubs laufen, desto mehr
Studien lassen sich mit ihrem Ergebnis zusammenführen.

### ⚠ Der Fallstrick beim Einrichtungsabgleich

Erster Anlauf: 86,6 % der Studien hatten angeblich Innofonds-Bezug, darunter
„Westküstenkliniken Brunsbüttel und Heide" mit 34 Studien. Ursache: **204 der
759 Namensvarianten im Innofonds-Bestand haben nach Abzug des Rauschens nur EIN
unterscheidendes Wort** — `{freiburg}`, `{koeln}`, `{heidelberg}`. Eine
Teilmengenregel darauf lässt jede Multizenterstudie durchgehen, die irgendeine
Klinik dieser Stadt nennt.

Jetzt: Einwortkerne treffen nur über den **exakten** Namen, sonst sind
**mindestens zwei gemeinsame unterscheidende Wörter** nötig. Quote fiel auf
68,5 %, die Spitzenliste wurde plausibel (Charité 70, UKE 35, Heidelberg 26).

**`py bestandsbezug.py` fährt den Gegentest** — zwölf Fälle, darunter die, an
denen der erste Anlauf gescheitert ist. Vor jeder Änderung an der Matchregel
laufen lassen.

## Design

Aus dem Bestand übernommen, nicht nachgebaut:

- **Farbtokens** der Knowledge-Hubs (hell und dunkel), `--action` ist das MVF-Gold.
- **Lato** 400/700/900 — die Hausschrift der Hubs und des Innofonds-Portals.
- **Netzleiste** (alle 15 Hubs + Übersicht) und **Fußleiste** aus
  `portal-vorlage/`. **Eine Quelle:** Wer sie dort ändert, baut diese Seite neu
  (`py seite.py`) und hat die Änderung auch hier.
- Die beiden Logos werden als `data:`-URI eingebettet, weil ein Artifact Bilder
  von fremden Hosts nicht lädt (CSP).

## Was die Karte nicht kann

Steht auch auf der Seite selbst, im Abschnitt „Was diese Karte nicht zeigt":

- **56 % des Registers fehlen** (Lizenz).
- **Nur registrierte Forschung.** Kleine, qualitative, nicht geförderte VF wird
  oft gar nicht registriert. Sie hat ein Ethikvotum — aber die 51 Kommissionen
  veröffentlichen keine Einzelvoten, nur Antragszahlen in ihren
  Tätigkeitsberichten (Nordrhein z. B. 437/448/484/425/274/242/270 Erstanträge
  2019–2025). **Das Dunkelfeld lässt sich dadurch in seiner Größe schätzen,
  aber nicht auflisten** — das wäre der nächste Ausbauschritt.
- **Kein Methoden- und kein Datenzugangsprofil** (Routinedaten? qualitativ?
  Zugang zum FDZ Gesundheit?). Steht im Register nicht und ist nur durch
  Selbstauskunft zu bekommen — das ist der Teil, für den es das DNVF bräuchte.
- **Keine offenen Stellen.**
- **Bundesland ist aus der PLZ genähert.** Postleitregionen folgen der Post,
  nicht der Landesgrenze; bei 101 von 710 Studien liegt die Zuordnung in einer
  Region, die über eine Landesgrenze läuft. Die Seite weist das aus.
- **143 Schreibweisen für rund 128 Kommissionen** — das Register normiert die
  Namen nicht. `bauen.py` führt sie grob zusammen.

## Erste Befunde, die der Prototyp liefert

- **140 von 263 abgeschlossenen Studien (53 %) tragen keine Publikationsangabe.**
  Im Gesamtregister: 4.556 von 10.570.
- **Jeder Datensatz trägt sein Ethikvotum** — Kommission, Nummer, Datum, Art
  (APPROVED 10.891, NO_APPROVAL_REQUIRED 212, PENDING 112). Eine
  bundeslandbezogene Auswertung der Ethikvoten ist damit erstmals möglich.
- **Rückwirkende Registrierung ist die Regel, nicht die Ausnahme:** 44,7 % des
  Registers wurde erst nach Studienbeginn angemeldet.

## Standort-Profilseiten

```
py standorte.py          # Profilseiten ab 2 Studien nach standort/
py standorte.py --ab 1   # alle
```

Vorbild sind die **Projekt-Profilseiten des Innofonds-Radars**: öffentliche
Seite mit Steckbrief, daneben die Blöcke Themen, Ethikvoten, Innofonds-Bezug
und MVF-Serie, darunter „Sie leiten diesen Standort?" mit Zugangsanforderung
per E-Mail — genau wie dort „Sie verantworten dieses Vorhaben?".

Eintragbar sind: **Personalsuche** (ja/nein plus Text), **aktuelle
Veröffentlichungen**, **Bücher und Buchbeiträge**, **Methoden und
Datenzugänge**, Ansprechbarkeit für Kooperationen, Sonstiges.

### ⚠ Der Endpunkt fehlt noch

`ENDPUNKT` in `standorte.py` ist leer. Die Formulare sagen das dem Nutzer
ehrlich und senden nichts, statt eine Einsendung vorzutäuschen. Für den
Betrieb braucht es auf dem MVF-Server eine PHP-Datei nach dem Muster von
`innofonds-korrektur.php`:

- nimmt JSON per POST,
- begrenzt auf eine Einsendung je Standort und Minute (HTTP 429),
- legt die Einsendung ab und schickt den persönlichen Link an die angegebene
  dienstliche Adresse.

**Das ist eine Serveränderung und geht über [[levan-mail]]** — in dieser
Sitzung wurde nichts dorthin gemeldet.

### Standortidentität über die Innofonds-Trägerliste

Das DRKS normiert Einrichtungsnamen nicht: **1.423 Schreibweisen stehen für
1.123 Standorte.** Die Charité allein erscheint unter 31 Schreibweisen (63
Studien), das UKE unter 13, Aachen unter 11 — der Unterschied ist oft nur ein
Binde- statt eines Gedankenstrichs.

Zusammengeführt wird über die **ROR-aufgelöste Trägerliste des
Innovationsfonds** (`innovationsfonds/db/ror_namen.json`, nur gelesen). Ein
Treffer dort gibt dem Standort eine stabile Kennung (die ROR-ID); ohne
Treffer bleibt der normalisierte Name die Kennung. Die Zahl der zusammengeführten Standorte steht im Lauf von `standorte.py`; sie wurden so
zusammengeführt. Jede Seite weist ihre zusammengeführten Schreibweisen aus.

**Noch nicht gelöst:** Campus- und Teilinstitutsnamen, die nicht in der
Trägerliste stehen, bleiben eigene Standorte (z. B. „Charité Campus
Charité Mitte", „Deutsches Herzzentrum der Charité").

### Die MVF-Serie als Standortbezug

`vfserie.py` hält die 45 Beiträge der Serie **„Versorgungsforschung made in …"**
(seit 2016, abgerufen 30.10.2026). 40 der 82 Profilseiten verlinken ihren
Beitrag. Zugeordnet wird über drei Wege, vom stärksten zum schwächsten:
gleicher Name, zwei gemeinsame Kennwörter, gleicher Ort plus ein Kennwort.

**Zwei Fehler, die der Gegentest gefangen hat** — `py vfserie.py` fährt ihn:

1. **Umlaute aufgelöst statt abgeworfen.** Die Rauschwortliste steht in der
   ae/ue/oe-Schreibweise, die Normalisierung machte aber a/u/o. Dadurch griff
   kein einziges Rauschwort mit Umlaut, „universitätsklinikum" wurde zum
   unterscheidenden Wort — und **Düsseldorf traf Heidelberg**.
2. **Der Ortsname im Einrichtungsnamen.** „Universität Duisburg-**Essen**"
   und „Elisabeth-Krankenhaus **Essen**" teilen das Wort „essen", also traf
   das Krankenhaus den Beitrag über das CINCH. Ortswörter fliegen jetzt aus
   dem Vergleich.

## Abdeckungstests

### Die DNVF-Gruppe der HochschullehrerInnen

`py kontrolle_dnvf.py` prüft die 52 Mitglieder gegen drei Ebenen. Ergebnis
vom 30.10.2026 — ein Trichter:

| | von 52 |
|---|---|
| im gesamten DRKS (Name und Ort) | 37 |
| davon im CC-BY-Teil | 29 |
| davon in der VF-Auswahl der Landkarte | **20** |

**15 Mitglieder stehen in keinem DRKS-Datensatz**, darunter der Sprecher der
Gruppe. Das ist kein Messfehler: Das Register nennt die Kontaktperson einer
Studie, oft die Koordination statt der Lehrstuhlinhaberin — und ein großer
Teil der Versorgungsforschung wird gar nicht registriert. Die Zahl misst
**Sichtbarkeit im Register**, nicht Forschungstätigkeit.

### Innovationsfonds: ergänzt, doppelt nicht

`py kontrolle_innofonds.py` gleicht die 861 Vorhaben des Innofonds-Radars über
Akronym und Titel gegen das DRKS ab:

- **367 (42,6 %)** über das Akronym gefunden, 2 über den Titel
- **477 (55,4 %)** stehen **nicht** im DRKS
- 15 Akronyme sind kürzer als vier Zeichen und als unsicher ausgewiesen

**Der Innovationsfonds ist damit eine Pflichtquelle, keine Dopplung.** Mehr
als die Hälfte seiner Vorhaben wäre ohne ihn unsichtbar.

### GEPRIS: nicht nutzbar

Die DFG-Projektdatenbank hat **keine offizielle API und keinen Export**. Ihre
`robots.txt` lautet `User-agent: * / Disallow: /` — erlaubt sind nur benannte
Suchmaschinen. **Ein automatischer Abruf ist damit nicht gestattet**, und es
wurde keiner gebaut. Wer GEPRIS einbinden will, muss die DFG fragen.

## Die beiden Hälften sind verbunden (30.10.2026)

Vorher lagen Karte und Profilseiten nebeneinander, ohne einen einzigen Link.
Jetzt führen drei Wege hin und zurück:

1. **Reiter** oben auf der Karte: `Studien` | `Standorte`. Der zweite zeigt
   alle Profilseiten als Kacheln, mit derselben Suche.
2. **Jede Studienkarte** verlinkt die Einrichtungen, die eine Profilseite
   haben - dunkelblauer Chip `Name · Profil`.
3. **Jede Profilseite** trägt dieselben Reiter und führt zurück auf
   `../landkarte.html` bzw. `#standorte`.

**Gemessen: 514 der 710 Studien (72,4 %) tragen mindestens einen
Standort-Link**, zusammen 842 Links. Die übrigen 196 nennen nur
Einrichtungen mit einer einzigen Studie - für die entsteht keine
Profilseite (`--ab 2`). Mit `py standorte.py --ab 1` wären es 1.123 Seiten
und 100 %, dafür 900 Seiten mit je einer Studie.

Die Verbindung läuft über das Feld `schreibweisen` in
`daten/standorte.json`: Es nennt je Profilseite alle Namensvarianten, unter
denen der Standort im Register auftaucht. **Deshalb muss `standorte.py` vor
`seite.py` laufen** - fehlt die Datei, bleibt die Karte bedienbar, aber der
Reiter Standorte ist leer, und `seite.py` sagt das.

### ⚠ Drei Klassen von Rauschen - der Fehler, der dreimal wiederkam

Beim Nachsehen der fertigen Seite fiel ein Standort auf, der dort nichts zu
suchen hatte: **„Landesdenkmalamt Baden Württemberg", 10 Studien.** Dahinter
steckten acht völlig verschiedene Träger - AOK, DRV, Kassenärztliche
Vereinigung, Krebsregister, RehaZentren -, die zu EINEM Standort verschmolzen
waren. Grund: Sie teilen zwei unterscheidende Wörter, `{baden, wuerttemberg}`,
und die Regel verlangt genau zwei.

Die Korrektur deckte zwei weitere Fälle derselben Art auf, jeder vom
Gegentest gefangen, nicht vom Auge:

| Klasse | Beispiel | was verschmolz |
|---|---|---|
| **Bundesländer** | `{baden, wuerttemberg}` | 8 Träger eines Landes |
| **Körperschaftsformen** | `{kassenaerztliche, vereinigung}` | KV Baden-Württemberg traf KV Nordrhein-Westfalen |
| **Fachgebiete** | `{psychiatrie, psychotherapie}` | 7 Kliniken aus 7 Städten; dazu `{kinder, jugendmedizin}` noch einmal 7 |

Alle drei sind dasselbe wie „Universitätsklinikum": eine **Gattung, kein
Name**. Sie stehen jetzt in `RAUSCHEN`. Die Stadtstaaten Berlin, Hamburg und
Bremen bleiben bewusst drin - dort ist der Name zugleich der Ort und
unterscheidet sehr wohl.

**Der Preis ist gering und fällt auf die sichere Seite:** Namen, deren Kern
dadurch leer wird, treffen weiterhin über den exakten Namen; sie treffen nur
nicht mehr über eine Wortmenge, die nichts unterscheidet. Die Verlinkung fiel
von 75,4 auf 72,4 Prozent - **diese drei Punkte waren falsche Links.** Die
Spitzenliste der Standorte wurde dafür plausibel: Charité 63, UKE 30,
Heidelberg 25, Aachen 19, MHH 17.

`py bestandsbezug.py` prüft jetzt beides: dass echte Einrichtungen treffen,
und dass Einrichtungen **gleicher Gattung in verschiedenen Städten NICHT
dieselbe Kennung bekommen**. Vor jeder Änderung an der Matchregel laufen
lassen.

## Der Aufbau folgt Marianns Vorgaben (Canvas 2, 30.10.2026)

Die Notizen liegen in `Claude-Daten/mariann-canvas2/notes.txt`. Übernommen
sind die Vorgaben, die für eine einzelne Seite gelten:

| Vorgabe | Zettel | umgesetzt als |
|---|---|---|
| Seite 1.240 px, Fliesstext 760 px | `n-Vorlage-breite` | `.wrap` / `.lesebreite` |
| Kopf: **ein** Satz, kein zweiter Absatz | `n-Main-1` | `.unter` |
| Reiter linksbündig, aktiv fett mit 3 px blauer Linie | `n-Main-0` | `.reiter` |
| Suchkasten ragt in den blauen Kopf | `n-Main-2` | `.blau` + `.suchkasten` |
| Suchfeld leer, grauer Platzhalter mit zwei Beispielen | `n-Main-3` | `::placeholder` #9AA5B4 |
| Hinweis unten rechts im Suchkasten | `n-Main-5` | `.suchfuss` - hier Quelle und **Abrufdatum**, die Lizenzpflicht |
| „Zum ersten Mal hier?" als eigener Kasten mit × | `n-Main-6` | `.ersteMal`, #E8EFF8 |
| EIN zuklappbarer Filterkasten, Pillen, „Alle Filter zurücksetzen" | `n-Main-11` | `.filterkasten` |
| Anzahl links, Kennzeichen als Raster rechts | `n-Main-12` | `.zaehlzeile` / `.legende` |
| Gleich hohe weisse Kacheln auf grauem Grund | `n-Main-8` | `.kz`, `.ortkarte` |
| Grenze links, **was stattdessen hilft** rechts | `n-Seite-Ueber-die-Hubs-6` | `.gzeile` |
| Kopf und Fuss aus EINEM gemeinsamen Baustein | `c1-kopfFuss` | `leisten.py` |

**Bewusst nicht übernommen:** Das Schliessen von „Zum ersten Mal hier?" wird
nicht gespeichert - das Versprechen der Hubs lautet „keine Cookies".

**Der Darstellungsschalter** (hell/dunkel/Gerät) kommt mit der Netzleiste und
läuft über das Cookie `mvf-theme` für ganz `.m-vf.de`. Er wirkt damit auf
dieser Seite genauso wie in den Hubs - ohne eigenen Code.

## ⚠ Forschungsstandort ist nicht Studienzentrum (30.10.2026)

Der Herausgeber hielt die 200 Standorte fuer unglaubwuerdig - zu Recht. So
viele Orte, an denen Versorgungsforschung betrieben wird, gibt es in
Deutschland nicht.

**Die Ursache:** `standorte.py` nahm jede im Datensatz genannte Einrichtung.
Das sind drei verschiedene Dinge, die das Register gleich aussehen laesst:

```
1.642 rekrutierende Einrichtungen in den 710 Studien
1.477 davon NUR rekrutierend, nie fuehrend   <- Praxen und Kliniken
  568 fuehrende Einrichtungen (PRIMARY_SPONSOR)
```

Eine Hausarztpraxis, die Teilnehmende in eine Studie einschliesst, betreibt
keine Versorgungsforschung. Jetzt gilt:

| | was es ist | eigene Seite? |
|---|---|---|
| **Forschungsstandort** | die fuehrende Einrichtung (`PRIMARY_SPONSOR`) | ja |
| **Studienzentrum** | rekrutierende Praxis oder Klinik | nein, nur genannt |
| **Geldgeber** | Kasse, Ministerium, Unternehmen | nein, steht in der Foerdererliste |

**Ergebnis: 82 statt 82 Profilseiten.** Charite 46, UKE 25, Aachen 13,
Goethe-Universitaet 12, Heidelberg 10.

Dabei fliegen **25 Studien von Unternehmen und 15 von Kostentraegern** aus
den Standorten heraus (`AUSGESCHLOSSEN` in `standorte.py`). Sie sind damit
nicht verschwunden - sie stehen als Geldgeber in `foerderer.json`. Der
Anlass war der Hinweis des Herausgebers: *„Novartis Pharma GmbH ist
Foerderer, kein Forschender."* Vorher standen AOK, Techniker Krankenkasse,
BARMER, Mobil Krankenkasse und Orthopy Health GmbH als
„Versorgungsforschungs-Standorte" auf der Karte.

### Wer traegt die Forschung? (`traegerart.py`)

Zweite Korrektur des Herausgebers am selben Tag. Ich hatte „Institut fuer
Allgemeinmedizin, Socium Bremen, ZI und RKI" pauschal
„Forschungseinrichtungen" genannt. Das ist falsch:

- **Institut fuer Allgemeinmedizin, Socium Bremen** - Hochschuleinrichtungen,
  deren Zweck Forschung ist.
- **ZI** - Zentralinstitut fuer die kassenaerztliche Versorgung, eine
  Einrichtung der Aerzteschaft (Traeger: KBV), die auch forscht.
- **RKI** - Bundesoberbehoerde im Geschaeftsbereich des BMG, die auch forscht.

Wer die Forschung traegt, bestimmt Auftrag, Finanzierung und Unabhaengigkeit.
Das steht jetzt auf jeder Profilseite und ist ein Filter auf der Karte:

| Studien | Traegerart |
|---:|---|
| 510 | Hochschule und Universitaetsmedizin |
| 42 | Krankenhaus oder Praxis |
| 25 | Unternehmen *(nicht als Standort gefuehrt)* |
| 24 | Fachgesellschaft, Verband oder Stiftung |
| 15 | Kostentraeger *(nicht als Standort gefuehrt)* |
| 11 | Selbstverwaltung im Gesundheitswesen |
| 11 | Gemeinnuetziger Traeger |
| 9 | Kommunaler oder kirchlicher Traeger |
| 9 | Ausseruniversitaere Forschungseinrichtung |
| 3 | Ressortforschung des Bundes |
| 50 | nicht zuzuordnen (7,1 %) |

**Die Reihenfolge der Regeln entscheidet.** „Neurologische Klinik,
Universitaetsklinikum Heidelberg" muss Hochschule werden, nicht Krankenhaus;
„Zentrum fuer Integrative Psychiatrie gGmbH" nicht Unternehmen, sondern
gemeinnuetzig. `py traegerart.py --gegentest` prueft 23 Faelle, darunter
alle vier aus der Korrektur.

#### ⚠ Das `é` in „Charité"

`norm()` loeste die deutschen Umlaute auf und warf alle uebrigen Akzente
**weg**: „Charité" wurde zu `charit`, das Muster `charite` traf kein
einziges Mal, und 11 Studien der Charite standen als „nicht zuzuordnen".
Richtig ist: erst die Umlaute zu ae/oe/ue, **dann** NFKD fuer die uebrigen
Akzente. Dieselbe Falle wie in `vfserie.py`, nur andersherum.

### Welche Wissenschaftsrichtung? (`fachrichtung.py`)

Deutsche VF-Institute tragen ihr Fach im Namen. Aber: **nur 136 von 709
Studien (19,2 %)** nennen es, weil die grossen Haeuser im Register bloss
„Universitaetsklinikum Heidelberg" angeben.

| Studien | Fach |
|---:|---|
| 47 | Allgemein- und Hausarztmedizin |
| 29 | Versorgungsforschung (als Fach benannt) |
| 20 | Sozialmedizin und Epidemiologie |
| 17 | Rehabilitationswissenschaft |
| 10 | Medizinische Psychologie und Psychotherapieforschung |
| 9 | Geriatrie und Altersforschung · 9 Medizinsoziologie |
| 8 | Palliativ- und Hospizforschung · 8 Gesundheitsoekonomie |
| 4 | Pflegewissenschaft · 4 Biometrie und Statistik |

**Es wird nichts geraten.** Wo der Name kein Fach nennt, steht das auf der
Seite - und im Filter gibt es dafuer eine eigene Auswahl („im Register nicht
genannt", 54 Standorte). Eine Schaetzung aus Titel und Zusammenfassung waere
moeglich, muesste aber als Schaetzung gekennzeichnet werden; das ist eine
Entscheidung des Herausgebers, keine des Skripts.

### Die Geldgeber (`foerderer.py`)

Das Feld `materialSupports` traegt je Eintrag einen vollstaendigen
Kontaktsatz. **Personennamen sind in allen 795 Eintraegen leer** - das sind
Institutionsanschriften.

566 Schreibweisen fuehren auf **484 Geldgeber**. Der Innovationsausschuss
allein stand unter 29 Schreibweisen, das BMBF unter 16.

| Studien | Geldgeber |
|---:|---|
| 100 | Innovationsausschuss beim G-BA, Postfach 12 06 06, 10596 Berlin |
| 50 | BMBF, Kapelle-Ufer 1, 10117 Berlin |
| 22 | BMG, Friedrichstrasse 108, 10117 Berlin |
| 20 | Gemeinsamer Bundesausschuss, 10596 Berlin |
| 10 | Stiftung Deutsche Krebshilfe, Buschstrasse 32, 53113 Bonn |

339 oeffentliche Nennungen verteilen sich auf nur **111** Geldgeber, 292
Nennungen „aus eigenen Mitteln" dagegen auf **250** Haeuser.

`py foerderer.py --gegentest` prueft, dass BMG, BMBF und BMFTR **nicht**
zusammenfallen - „Bundesministerium" ist ein Gattungswort und darf nie
gruppieren.

### Die Innofonds-Liste als Quelle (Hinweis des Herausgebers)

`innovationsfonds/db/ror_cache.json` ist die bessere Quelle als
`ror_namen.json`: **1.251 gepruefte Zuordnungen Rohname -> ROR-ID, Ort,
Bundesland, Koordinaten**, ganz ohne Wortmengen-Regel.

Gemessen: Sie deckt **20,9 %** der DRKS-Namen exakt ab - die Schreibweisen
sind andere. Sie ersetzt die Heuristik also nicht, sondern ueberstimmt sie
dort, wo sie greift. **Noch nicht eingebaut.**

Ein Nebenbefund: Wo beide Quellen etwas sagen, stimmt die PLZ-Naeherung in
**137 von 141 Faellen (97 %)**. Die vier Abweichungen sind genau die
Grenzregionen, die die Seite als unsicher ausweist (Jena, Cottbus, Luebeck,
FU Berlin). Die Koordinaten waeren der Weg zu einer echten Karte.

## Was vor dem Liveschalten fehlt

**Hart (ohne das geht es nicht live):**

~~1. Die beiden Hälften sind nicht verbunden.~~ **Erledigt 30.10.2026**, siehe
   oben: Reiter, Standort-Chips auf den Studienkarten, Rückweg auf jeder
   Profilseite.
~~2. Die Profilseiten tragen weder Netz- noch Fussleiste.~~ **Erledigt
   30.10.2026** über `leisten.py`; der Lizenzhinweis steht jetzt auf allen 200
   Profilseiten.
3. **Der Formular-Endpunkt fehlt** (siehe oben) - Serveränderung über
   [[levan-mail]]. Noch nichts gemeldet.
4. **Kein Auslieferungsweg.** Kein git, kein Repo unter `mvf-portal`, kein DNS.
   Die anderen Portale laufen über GitHub Pages plus Subdomain.

**Entscheidungen:**

- **Subdomain `studien.m-vf.de`** - vom Herausgeber am 30.10.2026 gewählt.
  Repo und DNS sind noch nicht angelegt.
- Mit oder ohne DNVF.

**⚠ Der Herausgeber hat den Live-Gang am 30.10.2026 ausdrücklich angehalten
(„warte mit live"). Nichts veröffentlichen, kein Repo, keine Meldung an
Levan, bis er es sagt.**

**Kann nach dem Liveschalten kommen:**

- Innovationsfonds als **zweite Quelle einbauen** (gemessen, nicht eingebaut:
  477 seiner Vorhaben stehen nicht im DRKS).
- Zweite Schicht Selbstauskunft (Methoden, Datenzugaenge, Stellen), Vorbild
  sind die Innofonds-Pruefseiten.
- Automatischer Nachlauf: `holen.py` laeuft nicht von allein, es gibt keine
  geplante Aufgabe.
- Bundesland genauer als ueber die PLZ.

## Die Einrichtungen im Netz: Repositorien und ROR (31.10.2026)

Der Auftrag war: „Es muss von jeder Uni solche Repositories geben. Die
suchen, mit den Institutionen verlinken und abgleichen" – ausdrücklich auch
für **Hochschulen**, nicht nur Universitäten.

### Was es wirklich gibt – und was nicht

Die Probe am genannten Beispiel (Publikationsliste Prof. Schmitt, ZEGV
Dresden) hat die Erwartung widerlegt: Das ist eine **von Hand gepflegte
Plone-Seite**. Freitextzitate in wechselndem Stil (2026 APA-artig, 2024
Vancouver-artig), Doppeleinträge derselben Arbeit, Impact-Faktoren mitten im
Text, Überschriften „Erst- oder Letztautorenschaft" / „Ko-Autorenschaft",
kein Export, keine Schnittstelle. Der einzige äußere Verweis geht auf ein
Google-Scholar-Profil. **Als Verweisziel taugt das, als Datenquelle nicht.**

Geprüft, was an zentralen Verzeichnissen abfragbar ist:

| Quelle | Zugang | Taugt wofür |
|---|---|---|
| **ROR** | offen, CC0 | Identität: ID, Typ, Ort, Koordinaten, Netzadresse, Namensvarianten. **Hochschulen enthalten**, Typ `education` |
| **OpenAlex** | offen, CC0 | hängt an derselben ROR-ID: Typ, Zahl der Arbeiten, Namensvarianten und die **eigenen Repositorien** der Einrichtung |
| **OpenDOAR** | **HTTP 403**, Schlüssel nötig | wäre das vollständigste Repositorienverzeichnis |
| **re3data** | offen (HTTP 200) | Forschungs**daten**, nicht Publikationen |
| **GERiT** (DFG) | keine Schnittstelle gefunden | 33.000 Einrichtungen bis auf Institutsebene, nur über die Oberfläche |
| **FIS-Landkarte** (KFiD/DINI) | Seite baut sich im Browser auf, kein Export | welche Einrichtung welches Forschungsinformationssystem betreibt |

Ergebnis der Kette `repositorien.py` für die 82 Forschungsstandorte:

```
Einrichtung eindeutig aufgeloest :  74 von 82 (90,2 %)
Netzadresse der Einrichtung      :  74 (90,2 %)
eigenes Publikationsrepositorium :  22 (26,8 %)
```

**Die 26,8 % sind nicht die Wahrheit über Deutschland, sondern über
OpenAlex.** Qucosa der TU Dresden zum Beispiel fehlt dort. Mehr geht erst
mit einem OpenDOAR-Schlüssel (kostenlos, Anmeldung) oder über die
OAI-PMH-Adressen direkt.

### ⚠ Die ROR-Namensauflösung ist unbrauchbar ohne Wächter

Gemessen am 31.10.2026, Rohergebnisse der ROR-Schnittstelle:

```
„Charité - Universitätsmedizin Berlin"
    -> Charité (0,94) ... aber NICHT als `chosen` markiert
    -> „Wasserstraßen-Neubauamt Berlin" (0,89)   nur wegen „Berlin"
„Zentralinstitut für die kassenärztliche Versorgung in Deutschland"
    -> „BIO Deutschland" (0,90)                  nur wegen „Deutschland"
„Institut für Allgemeinmedizin, Universitätsklinikum Frankfurt"
    -> Frankfurt (0,98) UND das Institut der LMU München (0,98), gleich hoch
```

Der `chosen`-Schalter von ROR hilft nicht: er lässt die Charité fallen.
`traegt()` in `repositorien.py` nimmt einen Treffer deshalb nur auf zwei
Wegen an, und der Gegentest prüft **22 Fälle**:

1. Ein **unterscheidendes Wort** kehrt wieder, und es muss das **Kopfwort**
   sein – das erste nicht-generische Wort des Namens.
2. Die Einrichtung hat gar keinen eigenen Namen, nur **Art und Ort**
   („Universitätsklinikum Frankfurt"). Dann müssen **beide** stimmen.

Dazu drei Sperren, jede aus einem echten Fehltreffer entstanden:

- **Punktwert unter 0,90 wird nicht betrachtet.** „Diploma Hochschule" kam
  mit 0,60 durch, „Institut für Forschung und Transfer" mit 0,82.
- **Landesteile sind Rauschen.** „Kleine Riesen Nordhessen gGmbH" dockte
  über „Nordhessen" an der „Diploma Fachhochschule Nordhessen" an.
- **Das Kopfwort muss in BEIDE Richtungen stimmen.** Trägt der Kandidat ein
  Kopfwort, das die Anfrage nicht kennt, ist er *enger* – ein Teil, nicht
  das Ganze. So fiel „LMU Klinikum München" → „Institut für Infektions- und
  Tropenmedizin" auf, das über die Variante „Tropeninstitut am LMU Klinikum
  München" sogar in Ort und Art übereinstimmte.

### Der Ortsabgleich ist die zweite, unabhängige Prüfung

Sie hängt nicht am Namen und fällt darum anders. Ohne die Tabelle
`STADT_GLEICH` (Munich/München, Cologne/Köln, Hanover/Hannover, Freiburg im
Breisgau) meldet sie **9 Fehlalarme** und verdeckt die echten Funde.

Mit ihr bleiben **6 ungeprüfte Zuordnungen** übrig; sie werden auf der Seite
**nicht verlinkt**:

| Standort | aufgelöst auf | warum verworfen |
|---|---|---|
| Institut für Allgemeinmedizin | Institut für Allgemeinmedizin (LMU) | Ort Düsseldorf vs. München |
| Institut für Allgemeinmedizin, UK Lübeck | UK Schleswig-Holstein | Ort Lübeck vs. Kiel (zwei Campus, eine ROR) |
| Rheinhessen-Fachklinik Mainz | dieselbe | Ort Alzey vs. Mainz |
| Vestische Kinder- und Jugendklinik Datteln | Universität Witten/Herdecke | die Klinik ist nicht die Universität |
| LMU Klinikum München | Institut für Infektions- und Tropenmedizin | Teil statt Ganzes |
| Universität Heidelberg | Medizinische Fakultät Mannheim | andere Einrichtung |

### ⚠ Zwei Fehler in der handgeprüften Innofonds-Trägerliste

`innovationsfonds/db/ror_cache.json` führt mit Punktwert **100,0**:

```
„Universität Heidelberg"   -> „Medizinische Fakultät Mannheim"
„LMU Klinikum München"     -> „Institut für Infektions- und Tropenmedizin"
```

Beides ist falsch. Die Datei wird hier **nur gelesen** – sie gehört der
Innofonds-Sitzung. **Dort melden, nicht hier ändern.**

### ⚠ Vierte und fünfte Klasse von Rauschen: Hochschulart und Allgemeinwörter

Der Abgleich gegen ROR hat einen Fehler in **unseren eigenen** Daten
aufgedeckt. Fünf der 82 Standorte trugen die falsche Stadt – Ostfalia saß in
Kempten, die Leibniz Universität Hannover in Rosenheim, die Katholische
Hochschule Mainz in Freiburg. Die Ursache war keine Ortsnäherung, sondern
**falsche Verschmelzung**:

```
[19] „Ostfalia Hochschule für Angewandte Wissenschaften" (5 Studien) war:
       Hochschule für angewandte Wissenschaften Kempten
       Hochschule für angewandte Wissenschaften München
       Zürcher Hochschule für angewandte Wissenschaften   <- Schweiz!
[28] „Helmholtz Munich" (3 Studien) war:
       German Cancer Research Center          (Heidelberg)
       Helmholtz Zentrum München
       Universität Bremen, SOCIUM             (Bremen)
```

**„Hochschule für angewandte Wissenschaften" ist keine Einrichtung, sondern
ein Typ** – und die drei Wörter erfüllen die Zwei-Wort-Regel aus sich heraus,
genau wie die zweiteiligen Bundesländernamen. Dasselbe gilt für Wörter, die
jede Forschungseinrichtung von sich sagt: „German Cancer Research Center"
dockte über {german, research} an Helmholtz München an, SOCIUM Bremen über
{forschungszentrum, gesundheit}.

### ⚠ Und ein struktureller Fehler: der erste Treffer statt des besten

Die alte Fassung von `Abgleich.innofonds()` nahm den **ersten** Kern mit zwei
gemeinsamen Wörtern und brach ab. Die Reihenfolge der Kerne ist aber die
eines Wörterbuchs, also willkürlich:

- „Westfälische Hochschule" **hatte sich selbst im Bestand** – genommen wurde
  die „Hochschule für Technik und Wirtschaft des Saarlandes", weil sie früher
  in der Liste stand.
- „Technische Hochschule Rosenheim" wurde zur „Leibniz Universität Hannover".

Jetzt gilt: bester Treffer, gemessen an (1) Zahl der gemeinsamen Wörter,
(2) möglichst wenige **ungedeckte** Wörter im Namen des Kandidaten. Das
zweite Maß war nötig, weil ein Gleichstand sonst die Charité zerriss:
„Charité - Universitätsmedizin Berlin" {berlin, charit} und „Berliner
Institut für Gesundheitsforschung" {berlin, charit, health, institute} teilen
beide zwei Wörter – aber der erste Kandidat ist restlos gedeckt, der zweite
bringt zwei fremde Wörter mit. Echter Gleichstand ist kein Treffer.

Wirkung auf den Bestand: 532 Schreibweisen → **449** Standorte (vorher 471),
Profilseiten wieder **82** – aber ein anderes, richtiges 82. Die Charité
steht wieder mit 41 Studien aus 23 Schreibweisen zusammen.

Bekannte Untergrenze, bewusst in Kauf genommen: Einwortkerne treffen nur
über den exakten Namen. „Hochschule Rosenheim" (3 Studien) und „Technische
Hochschule Rosenheim, Fakultät …" (2 Studien) bleiben darum zwei Standorte,
obwohl es dieselbe Hochschule ist. Zu wenig verschmelzen ist hier der
kleinere Schaden als zu viel.

`py bestandsbezug.py --gegentest` prüft jetzt **fünf** Klassen:
Bundesländer · Fachgebiete · **Hochschularten** · **Allgemeinwörter** ·
Erfundenes.

### Was die Studien-DOIs zusätzlich hergeben

170 der 710 Studien (23,9 %) nennen Ergebnispublikationen, insgesamt 388
DOIs. Probe über 100 davon gegen OpenAlex:

```
in OpenAlex gefunden            : 94 von 100 (94,0 %)
Arbeiten ohne ROR-Einrichtung   : 0
```

Das ist ein belastbarer Weg zu **Fachgebiet und Mitwirkenden auf
Studienebene** – das OpenAlex-Subfield des ersten Topics ergab Public Health
(12), General Health Professions (11), Clinical Psychology (7), Pediatrics
(6), Epidemiology (4). **Noch nicht eingebaut**, und bei Einbau zu
kennzeichnen: Die Einrichtungen einer Publikation sind alle Mitautoren einer
Multizenterstudie, nicht der Forschungsstandort.

### Neue Kette

```
holen -> hubbezug -> bauen -> standorte -> seite
                                 ^
                       repositorien.py (eigener Schritt, braucht Netz)
```

`repositorien.py` schreibt `daten/repositorien.json`; `standorte.py` liest es
und baut daraus den Kasten **„Die Einrichtung im Netz"** – Netzauftritt,
anklickbares Publikationsverzeichnis mit Zahl der Arbeiten, ROR-Kennung.
Er erscheint auf **68 der 82** Profilseiten; fehlt die Datei, bleibt der
Kasten leer und das Skript sagt das.

## Publikationen, Verzeichnisse und das Selbsteintragen (01.11.2026)

Drei Aufträge an einem Tag: den DOI-Weg gehen, zu jeder Einrichtung **alle
Verzeichnisse** verlinken, in denen sie vorkommt, und den Verantwortlichen
eine Möglichkeit geben, **selbst** einzutragen – Repositorien, neue
Studiengänge, Professuren, Stellen, eigene Kongresse.

### 1. Der DOI-Weg: `doi_bezug.py`

170 der 710 Studien nennen Ergebnispublikationen, 388 DOI-Angaben, davon
377 eindeutig. Über `filter=doi:a|b|…` in Stapeln zu 50 gegen OpenAlex:

```
Arbeiten gefunden : 357 von 377 (94,7 %)
Studien mit Fach  : 157 von 710 (22,1 %)
Einrichtungen     : 583  (MITAUTOREN!)
```

Der eigentliche Gewinn steht nicht in diesen Zahlen, sondern in der
**Vereinigung** mit dem bisherigen Weg über den Einrichtungsnamen:

```
Fach aus dem Namen :  136  (19,2 %)
Fach aus dem DOI   :  157  (22,1 %)
   davon neu       :  116
ZUSAMMEN           :  252  (35,5 %)
```

Fast eine Verdopplung. Die beiden Systematiken werden **nicht vermischt**:
Der Namensweg liefert deutsche Fachgebiete, OpenAlex eine englische
Systematik. Beide stehen getrennt auf der Seite, jede mit ihrer Herkunft.
Übersetzt wird nichts – siehe [[in-eigenen-worten-erfindet]].

Der Kasten „Aus den Ergebnispublikationen" nennt die mitwirkenden
Einrichtungen mit einem Satz, der dort stehen bleiben muss:

> **Das sind Mitautoren, nicht Forschungsstandorte.** Bei einer
> Multizenterstudie stehen hier die Partner aller beteiligten Häuser — wer
> die Studie leitet, sagt diese Liste nicht. Sie zählt auch nicht in die
> Studienzahl dieses Standorts.

Der Gegentest (`py doi_bezug.py --gegentest`) prüft vor allem die
DOI-Normalisierung – 14 Fälle, davon 7 **negative**: „siehe
Publikationsliste", „PMID 12345678", „10.1055" ohne Schrägstrich. Ohne das
wandert Müll in die Stapelabfrage und drückt die Fundquote, ohne dass man
den Grund sieht. Dazu 11 Prüfungen der Zuordnung, darunter: Eine
Einrichtung, die in zwei Arbeiten derselben Studie steht, darf die Studie
nur **einmal** zählen.

### 2. Alle Verzeichnisse: `verzeichnisse.py`

**Wikidata ist die Drehscheibe.** Über die Eigenschaft P6782 (ROR-ID) hängen
dort die Kennungen aller übrigen Verzeichnisse – mit je einer aufrufbaren
Einzelseite:

```
 52  Wikidata-Datenobjekt       52  Wikipedia-Artikel
 50  VIAF                       50  GRID
 49  Gemeinsame Normdatei (DNB) 45  ISNI
 22  Crossref-Förderkennung      4  Scopus-Affiliation
  9  re3data
```

384 Verweise auf 53 der 65 Standorte.

⚠ **Eine Falle, die lautlos null Treffer liefert:** Wikidata führt P6782 als
**blanke** Kennung (`001w7jn25`), nicht als Adresse. Fragt man mit
`https://ror.org/001w7jn25`, kommen null Zeilen zurück – und eine leere
Antwort ist kein Fehler, das Skript läuft sauber durch und schreibt nichts.
Genau so ist der erste Lauf ausgegangen.

Zweite Falle: Wikidata liefert ein **Kreuzprodukt**. Hat ein Haus zwei
Netzadressen und drei VIAF-Nummern, kommen sechs Zeilen. Je Feld wird die
erste Angabe genommen; der Gegentest prüft das.

**re3data trägt keine ROR-Kennung**, nur `institutionName`. Also wieder ein
Namensabgleich – aber **nicht** der aus `repositorien.py`:

> Der dortige Wächter verlangt das Kopfwort in **beide** Richtungen, weil
> ein Kandidat mit fremdem Kopfwort *enger* ist als die Anfrage. Für
> Einrichtungen stimmt das. Ein Repositorium ist aber **absichtlich** enger
> als sein Haus: „Zentrale Biomaterialbank der Charité" hat das Kopfwort
> „zentrale", das die Charité nicht kennt – und flog raus.

`traegt_repo()` prüft darum nur die Hinrichtung. Bekannte Untergrenze,
bewusst in Kauf genommen: Eine Einrichtung ganz ohne unterscheidendes Wort –
„Universitätsklinikum Freiburg" ist nur Art und Ort – findet nichts.
„FreiDok plus" bleibt unverbunden. Die Gegenprobe zeigt den Grund: Wer hier
lockerer wird, hängt die *Universität* Freiburg an das *Universitätsklinikum*
Freiburg. Beide Fälle stehen als `False` im Gegentest.

**Was nicht geht – gemessen, nicht vermutet:**

| Verzeichnis | Befund |
|---|---|
| OpenDOAR | HTTP **403** auf alles, auch auf die reine Webseite. Braucht einen kostenlosen Sherpa-Schlüssel. Wäre das vollständigste. |
| GERiT (DFG) | kein Endpunkt; `gerit.org` antwortet nicht einmal mit Fehlercode, `/api/…` gibt 404 |
| FIS-Landkarte | baut sich im Browser auf, kein Export |

Das steht so auch auf jeder Profilseite. Ein Verzeichnis, das wir nicht
prüfen können, wird nicht verlinkt – siehe [[auswahl-nennt-was-fehlt]].

### 3. ⚠ Die ROR-Kennung führt zusammen – und die Kette fing an zu schwingen

Beim Abgleich fiel auf: **11 ROR-Kennungen gehörten 22 Standorten.**
Siebenmal dasselbe Haus in Heidelberg (Klinikum plus sechs Abteilungen),
dreimal Lübeck, dazu Hannover, Bonn, Köln, Witten/Herdecke, Halle,
Rosenheim, Mainz, Würzburg, Erlangen.

Der Namensabgleich kann das nicht finden: „Universitätsklinikum Heidelberg"
und „Neurologische Klinik, Universitätsklinikum Heidelberg" teilen **kein**
unterscheidendes Wort – Heidelberg ist Ortsrauschen. Die ROR-Kennung ist das
zweite, namensunabhängige Merkmal, und sie fällt anders.

`nach_ror()` in `standorte.py` führt danach zusammen: 18 weitere Standorte,
**Profilseiten 83 → 65**. Heidelberg steht jetzt mit 25 Studien aus 9
Schreibweisen zusammen.

⚠ **Blind darf man ihr nicht folgen.** In der Innofonds-Trägerliste führt ROR
einen allgemeinen Satz „AOK", auf dem *AOK Bundesverband*, *AOK Hessen* und
*AOK NordWest* gelandet sind – drei verschiedene Körperschaften. Sperre:
Nennen beide Namen einen Ort oder ein Bundesland und sind diese
**verschieden**, bleiben sie getrennt. Die Sperre fängt den AOK-Fall nur zur
Hälfte („AOK Hessen" gegen „AOK Bundesverband" nennt nur einer einen Ort);
hier schadet das nicht, weil Kostenträger gar nicht Standort werden – wer
die Regel woanders benutzt, muss das wissen.

⚠⚠ **Und der Fehler, den erst das Nachmessen zeigte: Die Kette schwang.**

`repositorien.py` läuft auf dem Ergebnis von `standorte.py`, und
`standorte.py` liest jetzt `repositorien.json`. Hing die Zuordnung am
**Standortnamen**, fand der nächste Durchgang die schon verschmolzenen
Häuser als Einzelgruppen vor und löste die Verschmelzung wieder auf:

```
83 -> 65 -> 83 -> 65 -> 83 ...
```

Jeder einzelne Lauf sah dabei völlig gesund aus. Aufgefallen ist es nur,
weil die Kette **zweimal hintereinander** gelaufen ist.

Behoben, indem `repositorien.json` die **Schreibweisen** aus dem Register
mitführt und `nach_ror()` danach gruppiert. Schreibweisen ändern sich nie,
also steht die Gruppierung nach dem ersten Durchgang fest. Nachgemessen über
drei volle Durchgänge:

```
Durchgang 1: 83 Standorte -> 18 verschmolzen -> 65
Durchgang 2: 65 Standorte -> 18 verschmolzen -> 65
Durchgang 3: 65 Standorte -> 18 verschmolzen -> 65
```

`py standorte.py --gegentest` prüft das seitdem ausdrücklich mit: *„zweiter
Durchgang ändert nichts"*.

### 4. ⚠ Zum zweiten Mal: ein Variablenname aus einem anderen Kasten

`zeilen` gehört in `standorte.py` dem Fach-, Ethik- und Zentrenkasten. Mein
neuer Netzkasten benutzte denselben Namen – aber nur **innerhalb** von
`if rep and rep.get("geprueft")`. Bei jedem Standort ohne geprüfte Zuordnung
stand in `zeilen` darum noch der Wert des **Ethikkastens**, eine
Zeichenkette; `"".join(zeilen)` zerlegte sie in Einzelzeichen und baute sie
wieder zusammen. Auf der Seite „Kleine Riesen Nordhessen gGmbH" stand unter
*Die Einrichtung im Netz*: „Ethikkommission Fachbereich Humanwissenschaften
Universität Kassel · 2".

Heißt jetzt `netzzeilen` und wird **vor** dem `if` vorbelegt. Beim ersten Mal
war es `verzeichnis` gegen die Verzeichnisliste – dieselbe Falle, zweite
Auflage. Siehe [[bauketten-nicht-im-scratchpad]]: lange Schleifen mit vielen
Kästen brauchen Namen mit Präfix.

### 5. Selbst eintragen: das Formular je Standort

Der Kasten „Sie sind hier verantwortlich?" ist von vier auf **sieben
Abschnitte mit 20 Feldern** gewachsen:

| Abschnitt | Felder |
|---|---|
| Zugang | dienstliche E-Mail, Name und Funktion |
| Die Einrichtung im Netz | **Repositorien** (mehrzeilig), Netzauftritt, Zuordnung richtig? (ja / falsche Einrichtung / nur ein Teil) mit Freitext |
| Lehre | **Studiengänge**, Promotions- und Weiterbildungsangebote |
| Menschen | **Professuren**, wissenschaftliche Mitarbeitende, Ansprechperson |
| Offene Stellen | sucht Personal?, **Ausschreibungen** mit Frist |
| Eigene Kongresse und Veranstaltungen | **Veranstaltungen**, regelmäßige Reihen |
| Forschung | Veröffentlichungen, Bücher, Methoden, fehlende Studien, Kooperationen |

Zwei Entscheidungen, die man nicht übersehen darf:

1. **Der Netzkasten erscheint IMMER** – auch wenn wir nichts gefunden haben.
   Gerade dann: Er ist die Einladung, es selbst einzutragen. Ein
   stillschweigend fehlender Kasten sieht für die Verantwortlichen so aus,
   als sei nichts zu melden. Ohne Fund steht dort: *„Zu diesem Standort
   haben wir keinen gesicherten Verzeichniseintrag … dann verlinken wir
   lieber nichts als das Falsche."*
2. **Der Verweis springt ins richtige Feld.** `a.zum-formular` mit
   `data-feld="repositorien"` klappt das `<details>` auf, hebt den Kasten
   kurz hervor und setzt den Fokus. Ein bloßes `#eintragen` landet auf einer
   Überschrift, und der Mensch sucht selbst weiter.

Ausschreibungen zeigen wir **mit Frist** und nehmen sie danach von der
Seite; das Formular sagt das und verlangt die Frist.

Der `ENDPUNKT` ist weiterhin leer – das Formular sagt das ehrlich und sendet
nichts. Solange bleibt alles davon ein Prototyp.

### Neue Kette

```
holen -> hubbezug -> bauen -> standorte -> seite
                                 ^  ^
                   repositorien.py  |   (Netz, einmal je Standortsatz)
                   verzeichnisse.py |   (Netz, baut auf repositorien.json)
                   doi_bezug.py ----+   (Netz, unabhängig)
```

`repositorien.py` und `standorte.py` sind **wechselseitig** – darum: nach
einer Änderung an der Zusammenführung die Kette **zweimal** laufen lassen
und prüfen, ob die Standortzahl stehen bleibt.

## Karte, Ranglisten, Personen — und was die 710 wirklich sind (01.11.2026)

### ⚠ Zuerst das Wichtigste: Die 710 sind ein Ausschnitt

Auf die Frage „das sollen alle Versorgungsforschungsstudien eines Jahres
sein? der letzten 10? das kann nicht sein" — nachgemessen am ganzen Export:

```
DRKS-Gesamtexport                              22.737 Einträge
davon mit Versorgungsbezug (ganzes Register)    1.298   (5,7 %)
davon unter CC BY 4.0, also zeigbar               710   (55 %)
──────────────────────────────────────────────────────────────
Es gibt sie, wir dürfen sie nur nicht zeigen      588
```

**Die Lizenz ist in Wahrheit ein Zeitfilter.** CC BY 4.0 gilt nur für
Einträge ab 2025 registriert **oder aktualisiert**:

```
 Jahr   VF gesamt   davon zeigbar
 2015         42          1    2 %
 2018         79         19   24 %
 2021        123         45   37 %
 2024        117         88   75 %
 2025        151        151  100 %
 2026        225        225  100 %
```

Die 53 Prozent aus 2025/26 sind kein Forschungsboom, sondern ein
Lizenzartefakt. Ältere Einträge sind fast nur dabei, wenn sie noch laufen
und darum aktualisiert wurden — **abgeschlossene Forschung fehlt am
stärksten.**

Daraus folgt für jede Auswertung auf dieser Grundlage: Sie misst, **wer
zuletzt registriert hat**, nicht wer über die Jahre am meisten geforscht
hat. Dieser Satz steht so unter der Rangliste und muss dort bleiben.

`bauen.py` zählt den Versorgungsbezug seitdem im **ganzen** Register mit
(`vf_im_register`, `vf_nicht_zeigbar`) — gezählt, nicht wiedergegeben. Der
Kasten „Dies ist ein Ausschnitt, kein Gesamtbild" steht **über** den
Kennzahlen, die er einordnet, und ist **nicht wegklickbar**. Der alte Satz
„Nur 44 Prozent des Registers" war eine Aussage über Datensätze und hat die
eigentliche Zahl verschwiegen.

### Das Mitmach-Formular: aus der Lücke eine Einladung

Die Lücke ist lösbar, wenn die Einrichtungen selbst eintragen. Darum auf
der Hauptseite `#mitmachen` — für alle, auch ohne Profilseite:

| Abschnitt | Felder |
|---|---|
| Zugang | Einrichtung, dienstliche E-Mail, Name und Funktion |
| **Ist das eine neue Einrichtung?** | neu / bestehend, seit wann, Arbeitsschwerpunkte |
| Studien, die hier fehlen | Studien (auch nicht registrierte), Ergebnispublikationen |
| Die Einrichtung im Netz | Repositorien, Netzauftritt, ROR-Kennung |
| Lehre, Menschen, Stellen, Veranstaltungen | je ein Feld |

**Der Fall, der das Formular überhaupt nötig macht:** Eine neu gegründete
Einrichtung kann in einer Karte aus dem Studienregister **gar nicht**
auftauchen, solange sie keine Studie registriert hat. Die Medizinische
Universität Lausitz – Carl Thiem ist genau so ein Fall. Der Text sagt das
ausdrücklich und nennt sie als Beispiel: *„Tragen Sie sich trotzdem ein:
Wir legen die Einrichtung an, auch wenn das Feld ‚Studien' leer bleibt."*

### Die Karte: mitgeliefert, nicht nachgeladen

`kontur.py` holt **einmal** den Umriss Deutschlands aus Natural Earth
(1:50m, **Public Domain**, über das Paket `world-atlas`) und entpackt das
TopoJSON hier — Bogenketten, negative Indizes, Delta-Kodierung,
Quantisierung. Auf der Seite stehen nur fertige Koordinaten: 6 Ringe,
561 Punkte, 12 KB.

**Warum keine Kartenbibliothek:** Ein Kachelserver bekommt jede Bewegung
der Lesenden zu sehen. Das Versprechen der Knowledge-Hubs lautet „keine
Cookies". Also Umriss einbetten, SVG zeichnen, fertig — keine fremden
Aufrufe.

⚠ **Der Fehler, den der erste Versuch gemacht hat:** Längengrade in **Grad**
und Breitengrade in **Mercator-Einheiten** (die sind im Bogenmaß) gemischt.
Die Spannweiten unterscheiden sich dann um den Faktor 57 — Deutschland wird
zu einem waagerechten Strich. Beide Achsen gehören ins Bogenmaß.

Kreise nach **Fläche**, nicht nach Radius: Ein Kreis mit doppeltem Radius
sieht viermal so groß aus und übertreibt den Unterschied.

52 der 65 Standorte sind eingezeichnet. Die 13 ohne Punkt stehen als Satz
unter der Karte: *„ein Punkt an der falschen Stelle wäre schlimmer als
keiner."* Koordinaten nur aus **geprüften** Zuordnungen (`repositorien.py`,
OpenAlex `geo`, mitgeprüft vom bestehenden Ortsabgleich).

### Personen je Standort — ausdrücklich ohne Rangplatz

`doi_bezug.py` führt jetzt auch die Autor:innen mit: 3.775 Nennungen,
2.388 verschiedene Personen, 69,5 % mit ORCID. Je Person wird die
**Reihenfolge der Autorenschaft** (first / middle / last) und ihre
**eigene ROR-Kennung in dieser Arbeit** gespeichert — ohne letzteres ließe
sich auf einer Standortseite nicht sagen, wer von dort kommt und wer
Mitautor:in eines anderen Hauses ist.

⚠ **Warum es keine Hitliste der Forschenden gibt**, obwohl die Daten es
hergäben:

```
100 Arbeiten -> 1.205 Nennungen -> 871 Personen -> 1,38 Nennungen je Person
```

1,38 ist die Antwort: **Es gibt keine Spitze.** Die vermeintliche Spitze
kam aus einer einzigen Studie — DRKS00024494, ein Register für
immunvermittelte Neuropathien in Bochum, das **21 DOIs** nennt, mehr als
jede andere der 710. Ihre vier Erstautor:innen erschienen dadurch je sechs-
bis siebenmal. Die Liste hätte nicht gemessen, wer viel forscht, sondern
welche Studie viele Publikationen eingetragen hat:

```
Median DOIs je Studie        :  1
Die 5 größten Studien stellen: 80 von 388 DOIs = 21 %
```

Geprüft wurde auch, ob OpenAlex eine saubere Grundlage hergibt: **Es gibt
dort kein Thema „Versorgungsforschung"** — die Suche liefert
Krebsfrüherkennung und Stadtgrün. Nach Werkzahl sortiert käme Hermann
Brenner mit 3.240 Arbeiten; das misst ein Lebenswerk, nicht unser Feld.

Statt einer Rangliste darum auf jeder Profilseite „Wer hier veröffentlicht
hat", sortiert, aber **ohne Platzziffern**, mit ORCID-Verweis und dem Satz:
*„Keine Rangliste. … Wer hier fehlt, hat nicht weniger geforscht, sondern
führt keine Studie mit Ergebnis-DOI."*

### ⚠ Die Schwelle von 3 Punkten: geprüft und bestätigt

Der Verdacht war, die 353 Studien genau an der Schwelle hingen an
Allerweltswörtern wie „Lebensqualität" (244 Treffer, häufigster Auslöser).
Am **Rohtext** nachgemessen — nicht am gekürzten `kurz`-Feld, das unter
400 Zeichen abschneidet und beim ersten Versuch 111 falsche „keine
Treffer" erzeugte:

```
Woraus bestehen die 3 Punkte?
   2+1     227 Studien
   3       110 Studien   <- EIN Begriff der stärksten Klasse
   1+1+1    16 Studien   <- nur hier ist der Verdacht berechtigt
```

110 der 353 stehen auf einem einzigen Begriff der stärksten Klasse
(„Versorgungsforschung", „Routinedaten", „Regelversorgung"). Nur **16**
Studien ruhen ausschließlich auf 1-Punkt-Begriffen.

**Die unabhängige Gegenprobe** — nicht der Text, sondern das Fachgebiet der
Ergebnispublikationen in OpenAlex:

```
Punkte          Studien     VF-nah     Anteil
2 (ausgeschlossen)   79        26        33 %   <- Gegentest
3 (Schwelle)         52        25        48 %
4-5                  63        40        63 %
6-8                  25        17        68 %
```

Monoton steigend, und die **ausgeschlossenen** Studien schneiden deutlich
schlechter ab als die an der Schwelle. Damit ist die Schwelle eine
Messung und keine Willkür — siehe [[massstab-braucht-gegentest]].

**Entscheidung: nichts entfernt.** Die Schwelle leistet nachweislich
Arbeit. Dass die Trefferwahrscheinlichkeit an der Schwelle mit 48 % deutlich
unter den 63–68 % darüber liegt, ist eine ehrliche Eigenschaft der Daten,
kein Fehler. Offen (Peters Entscheidung): ob die Punktzahl als Maß für die
Sicherheit des Versorgungsbezugs auf der Seite sichtbar werden soll.

---

## Koordinaten: Einrichtung, sonst Stadt (01.11.2026)

Die Karte zeigt jetzt **alle 63 Standorte**, vorher 52.

```
Lage der Einrichtung   52   gefüllter Kreis
Lage der Stadt         11   hohler Kreis, gestrichelt
```

Die elf hohlen sind größtenteils kein Fehler, sondern der Erfolg des
Wächters: Die ROR-Kennung gehört zur Mutterorganisation in einer anderen
Stadt.

```
Institut für Allgemeinmedizin, UK Lübeck    ROR-Kennung sitzt in Kiel
Rheinhessen-Fachklinik Mainz                Kennung in Mainz, Klinik in Alzey
Vestische Kinder- und Jugendklinik Datteln  Kennung ist Uni Witten/Herdecke
```

Ein gefüllter Punkt dort wäre eine Behauptung, die nicht stimmt. Der ORT
aus dem Register stimmt dagegen. `ortskoordinaten.py` baut die Tabelle aus
vier Quellen, in dieser Reihenfolge:

```
eigene geprüfte Standorte    35 Städte
Innofonds-Cache (nur lesen) 137 Städte
ROR, nach Ortsnamen gefragt
Wikidata, nach der SIEDLUNG gefragt
```

### ⚠ Warum Wikidata nötig war

ROR führt **„DRK Krankenhaus Alzey" und verortet es in Hachenburg**, 130
Kilometer entfernt. Der Ortsabgleich hat den Treffer abgelehnt, sonst
stünde ein Punkt im Westerwald. Eine Einrichtung, die den Ort im Namen
trägt, sitzt nicht unbedingt dort.

Wikidata wird deshalb ausdrücklich nach einer **Siedlung in Deutschland**
gefragt (`P31/P279* Q486972`, `P17 Q183`), nicht nach einer Einrichtung.
Ohne diese beiden Bedingungen trifft die Abfrage auch Vereine, Bahnhöfe und
Verwaltungsgebilde gleichen Namens.

## ⚠ Der Wächter verglich Deutsch und Englisch Wort für Wort

`universitaet` gegen `university`: beide stehen in `KLASSE`, verglichen
wurde aber das Wort. Dadurch scheiterte „Universität Heidelberg" an
„Heidelberg University", und mit ihr jede englische ROR-Schreibweise.

`KLASSEN_GLEICH` bringt sie auf eine Form. **Nur was wirklich dasselbe
ist:** Universität und Universitätsklinikum bleiben getrennt, sonst hängt
die Universität am Klinikum. Der Gegentest prüft beide Richtungen, sechs
Fälle.

Dabei fiel auf, dass `technology` noch als unterscheidendes Wort galt,
obwohl es eine Gattung ist wie „technische". Jetzt in `KLASSE`.

Wirkung: eine Zusammenführung mehr, und sie ist richtig. „Universität
Heidelberg" hat „Ruprecht-Karls-Universität Heidelberg" aufgenommen.
64 → **63 Standorte**, Charité bei 46 Studien aus 24 Schreibweisen.

## Wenn eine Studie die Zahlen beherrscht

Gemessen über alle Standorte: Bei zweien stammen mindestens 60 Prozent
aller Arbeiten aus **einer einzigen Studie**.

```
Ruhr-Universität Bochum          21 von 21 Arbeiten (100 %)  -> 62 Personen
Universitätsklinikum Heidelberg  18 von 27 Arbeiten ( 67 %)  -> 47 Personen
```

Bochum hat 2 Studien und 62 Personen, die Charité 46 Studien und 23. Ohne
Hinweis liest man die 62 als Größe des Hauses, dabei ist es das Team einer
Studie. Darum steht es jetzt im Kasten: *„Alle davon stammen aus dieser
einen Studie, was die Zahlen unten prägt."*

## Personen je Standort, in der Fläche gemessen

```
Standorte gesamt             63
ohne geprüfte ROR            11   kein Kasten
mit ROR, aber ohne Arbeiten  21   kein Kasten
mit Personen-Kasten          29   zusammen 441 Personen
```

## Die Punktzahl ist sichtbar (01.11.2026)

Jede Studienkarte trägt jetzt einen Chip mit drei Punkten:

```
stark            137    6 Punkte und mehr
deutlich         220    4 bis 5 Punkte
an der Schwelle  353    3 Punkte
```

Dazu ein Filter. Beim Zeigen auf den Chip erscheint die Punktzahl, **die
auslösenden Begriffe** und was die Stufe bedeutet.

### Warum drei Stufen und nicht fünf

Weil nur drei messbar sind. Das Merkmal ist nicht geschätzt, sondern an
einem **unabhängigen** gemessen: dem Fachgebiet, das OpenAlex den
Ergebnispublikationen gibt.

```
2 Punkte (nicht aufgenommen)   33 % versorgungsnah
3 Punkte (an der Schwelle)     48 %
4 bis 5 Punkte                 63 %
6 und mehr                     68 %
```

Zwischen 4 und 5 ist kein Unterschied zu sehen, zwischen 3 und 4 schon.
Darum die Grenze dort.

### Was der Chip nicht ist

Keine Wertung der Studie. Er sagt nur, wie sicher **unsere Zuordnung**
ist. Darum stehen die auslösenden Begriffe dabei: Eine Zahl ohne Grund ist
eine Behauptung, eine Zahl mit Grund ist nachprüfbar.

`seite.py` behält dafür bis zu drei `vf_begriffe` je Studie. Das kostet
rund 70 KB und ist es wert.

## studien.m-vf.de mit HTTPS (01.11.2026)

```
Pages        built
Zertifikat   approved, gültig bis 30.01.2027
HTTPS        erzwungen
```

### ⚠ Das Zertifikat kam nicht von selbst

Nach dem DNS-Wechsel stand `https_certificate` eine Stunde lang auf
`null`, obwohl DNS richtig auflöste und HTTP mit 200 antwortete. Ein PUT
mit `https_enforced=true` wird in diesem Zustand abgelehnt.

Was geholfen hat: die Domäne **entfernen und neu setzen**.

```
gh api -X PUT repos/<repo>/pages -f cname=""
gh api -X PUT repos/<repo>/pages -f cname="studien.m-vf.de"
```

Danach war das Zertifikat sofort `approved`.

**Nebenwirkung, mit der man rechnen muss:** In dem Moment ohne Domäne
schlagen die Pages-Bauten fehl, weil die `CNAME`-Datei im Repo weiter eine
verlangt. Zwei Bauten standen auf `errored`. Ein angeforderter Neubau
(`gh api -X POST repos/<repo>/pages/builds`) räumt das auf. Kein Schaden,
aber der Handgriff ist nichts für nebenbei.

`https_scharf.sh` wartet bis zu einer Stunde auf das Zertifikat und
erzwingt HTTPS dann selbst. Kommt in der Stunde nichts, ist der
Handgriff oben dran.

### ⚠ Und: Die API schreibt dabei ins Repo

Ein `PUT .../pages -f cname=...` legt GitHub als **Commit im Repo** ab,
„Delete CNAME" und „Create CNAME". Wer danach pusht, bekommt

```
! [rejected]  main -> main (fetch first)
```

Das ist kein Konflikt, nur ein Vorsprung. Erst `git fetch`, dann ansehen,
was dazugekommen ist, dann darauf aufsetzen. Hier war der Endzustand
beider Seiten identisch (CNAME = studien.m-vf.de).

## Listen, Sprungmarken und das Eintragen (02.11.2026)

Peter Stegmaier hat am 01.11.2026 drei Dinge nacheinander gefragt, die
alle dieselbe Ursache hatten:

> „wie sind die sortiert? alfabetisch? filter möglich?"
> „keine links klickbar, warum?"
> „nicht klickbar, wie sortiert? Können personen profile anlegen und
> pflegen?"

### Was gemessen war

| | vorher | jetzt |
|---|---|---|
| Zeilen in `institutionen.html` | 440 von 2.430 | **2.430** |
| Zeilen in `forschende.html` | 90 von 5.395, teils doppelt | **5.395** |
| Zeilen mit Sprungmarke | 0 | **7.825** |
| Zeilen mit Ziel | 165 + 1.321 | **alle** |
| Sortierung genannt | nein | ja, und umschaltbar |

### Die Steuerung: `teile/liste.js`

Die Seite liefert **alle** Zeilen aus, richtig sortiert, jede mit `id`.
`liste.js` legt darüber: Sortierfeld, Filter, Suchfeld, Mengengrenze je
Abschnitt. Ohne JavaScript ist die Liste lang, aber vollständig und
richtig sortiert.

Der Bauplan steht in `seiten.py`:

* `steuerleiste(felder, suche)` baut die Leiste, **`hidden`** — `liste.js`
  deckt sie auf. Eine Leiste, die ohne JavaScript nichts tut, zeigen wir
  nicht an.
* `haus_zeile(e, art, gesehen)` und `zeile(k, p)` schreiben die
  Sortierschlüssel als `data-`Attribute.
* `vergleichbar()` muss zu `norm()` in `liste.js` passen, sonst findet
  das Filterfeld „Münster" nicht unter „Muenster".
* `sortname()` ist `vergleichbar()` ohne führende Nicht-Buchstaben.

> ⚠ **Nicht auf Nachladen umstellen.** Die Personenzeilen tragen die
> Sprungmarken, zu denen die Suche verlinkt. Was erst JavaScript baut,
> ist beim Sprung noch nicht da. Das kostet 269 KB gzip auf
> `forschende.html`, und das ist der Preis dafür, dass 4.615 Links
> ankommen.

> ⚠ **Der Sprung muss dreimal angefahren werden.** `malen()` deckt bis zu
> 5.345 Zeilen auf, die Seite wächst dabei von 15.000 auf 530.000 Pixel,
> und der Browser holt seinen eigenen Sprung später nach. Gemessen:
> `#betzler-felix` landete 115.283 Pixel unter der Zeile. `hin()` fährt
> nach dem Umbruch, nach `load` und nach 350 ms. Dazu
> `.haus { scroll-margin-top: 140px }`, weil die Leiste oben klebt.

### Die Sprungmarke steht in den Daten

`personen.py` setzt `anker` für **alle** Personen, gebildet aus dem
Zusammenführungsschlüssel durch `ankername()`. `suchindex.py` holt
dieselbe Funktion.

> ⚠ **Die Regel darf sich nicht ändern.** Die Anker stehen als Adresse in
> `suchindex.json` und in Lesezeichen.
> ⚠ **Nicht am Bindestrich zurückrechnen.** „Niepraschk-von Dollen" wird
> `niepraschk-von-dollen-lena`, und daraus ist der Schlüssel nicht
> wiederzugewinnen. Der Schlüssel steht als Feld `k` im Index.

Vorher entstand `anker` als Nebenprodukt in der Belegschleife: 4.615 von
5.395 Personen hatten einen, 779 nicht.

### `kontrolle_anker.py` — kommt jeder Link an?

```
py kontrolle_anker.py
```

Prüft gegen die **gebauten Dateien**, nicht gegen die Daten. Wer gegen
die Daten prüft, prüft seine eigene Absicht.

Die Gegenprobe nimmt einer Zeile die Sprungmarke weg und verlangt, dass
die Prüfung das meldet. Eine Prüfung, die nie fehlschlägt, prüft nichts.

> ⚠ Im Quelltext steht `id="n&#x27;doye-ramatoulaye"`, im Browser ist die
> Marke `n'doye-ramatoulaye`. Ohne `html.unescape` meldet die Prüfung
> einen Fehler, den es nicht gibt.

### `eintragen.html` — die Seite, auf die drei Links zeigen wollten

Drei Stellen verwiesen auf „Zum Formular" und meinten
`standort-vorlage.html`. Das ist eine **Vorlage mit 17 Platzhaltern**.
Wer klickte, sah `{{NAME}}` als Überschrift.

Das Einrichtungsformular steht jetzt einmal in
`teile/formular-einrichtung.html` und wird an zwei Stellen eingesetzt:
`standorte.py` füllt damit `{{FORMULAR}}`, `seiten.py` baut daraus
`eintragen.html`. Dazu ein eigenes Personenformular.

Jede Zeile ohne eigene Seite führt mit `?art=…&name=…` hierher, und der
Name steht dann schon im Feld.

> ⚠ Der Name kommt aus der Adresszeile. `teile/eintragen.js` setzt ihn
> nur in Formularfelder und per `textContent`, nie als HTML.

Absenden läuft wie auf den Innofonds-Prüfseiten: POST an einen Endpunkt
auf dem MVF-Server. **`ENDPUNKT` ist noch leer.** Solange sagt die Seite
das und öffnet eine vorbereitete E-Mail an `info@m-vf.de`.

### Drei Fehler, die erst „Name A bis Z" sichtbar gemacht hat

**Nachname und Vorname waren bei 4.056 von 5.395 Personen vertauscht.**
In `personen.py` stand `nach, _, vor = name.rpartition(" ")`. `rpartition`
gibt `(davor, Trenner, danach)` — der Nachname steht **hinten**. „Neil K.
Aaronson" wurde Nachname „Neil K.". Es fiel nicht auf, weil nichts die
beiden Felder anzeigte. Berichtigt; 59 bleiben ungenau, das sind
mehrteilige Nachnamen („de Bock", „Bravo Guijarro"), bei denen nur das
letzte Wort genommen wird.

> Die Anker hingen nie daran. Sie kommen aus dem Schlüssel, und der war
> immer richtig.

**Die vier Voreinstellungsknöpfe taten nichts.** `liste.js` suchte sie mit
`raum.querySelectorAll`, sie stehen aber im Hinweiskasten **über** der
Liste, also außerhalb von `.listenraum`.

**Ein Bereichsschnitt zwischen zwei Funktionen nahm eine dritte mit.**
`patch_listenseiten.py` schnitt von `inhalt_forschende` bis zum nächsten
`inhalt_studien`. Dazwischen lag `inhalt_eintragen`. Der Bau meldete es,
weil der Bauplan die Funktion noch nannte — ohne diesen Eintrag wäre die
Seite lautlos verschwunden.

### Die Lücke zwischen 1.321 und 581

Die Seite nannte „1.339 haben ein Profil" und „581 mit MVF-Beiträgen" und
schwieg dazu. Gemessen, steht als `zuordnung` in `suchindex.json`:

| | |
|---|---|
| Beiträge mit Autorenangabe | 895 |
| Autorennennungen darin | 1.747 |
| einer Person zugeordnet | **1.016** → 581 Personen |
| nur eine Initiale als Vorname | **724** |
| ohne Vornamen | 7 |

Die 724 sind kein Fehler, sie sind unsere Regel:
`personenschluessel()` verwirft eine bloße Initiale, weil „Schmidt, A."
mit jeder anderen Schmidt zusammenfiele. Die Seite sagt das jetzt.

> ⚠ Die Quote wird dort gezählt, wo die Zuordnung geschieht. Wer sie
> woanders nachrechnet, rechnet irgendwann etwas anderes.

Nebenbei: Die Zählung `aus_wordpress` sagte 1.339, gezählt wurden 1.321
Profile. Die Seite nimmt jetzt die gemessene Zahl.

### Die Hubs waren auch auf `mvf.html` noch ausgesperrt

Dort stand bis zum 01.11.2026, zu den Hub-Beiträgen lägen „nur PMID und
DOI vor, keine Titel". Gemessen: 5.880 Einträge, 5.880 mit deutschem
Titel, 5.880 mit deutscher Zusammenfassung.

> ⚠ Eine Aussage über den eigenen Bestand gehört nicht in den Seitentext.
> Sie veraltet dort, ohne dass es auffällt. Dieselbe Behauptung stand an
> drei Stellen und wurde an zweien berichtigt.

### Die Kette, wie sie heute ist

```
py holen.py        # DRKS-Gesamtexport
py hubbezug.py     # PMIDs der 15 Hub-Archive -> DOIs
py bauen.py        # Auswahl, Zuordnung  -> daten/landkarte.json
py einrichtungen.py
py standorte.py    # Profilseiten + daten/standorte.json
py foerderer.py
py suchindex.py    # MUSS vor personen.py
py personen.py
py seiten.py       # die acht Seiten
py seite.py        # landkarte.html

py seiten.py --gegentest
py suchindex.py --gegentest
py personen.py --gegentest
py kontrolle_anker.py
```

> ⚠ **Die Kette zweimal laufen lassen.** `suchindex.py` und `personen.py`
> hängen wechselseitig zusammen. Nachgemessen am 02.11.2026: Nach dem
> zweiten Lauf sind die Seiten byteweise gleich.

---

## Der Formular-Endpunkt und die Suchlücke (02.11.2026)

### Zwei Endpunkt-Konstanten, mit Absicht

In `standorte.py` stehen **zwei**:

    ENDPUNKT            = "https://www.monitor-versorgungsforschung.de/studien/studien.php"
    ENDPUNKT_EINTRAGEN  = ""

Das ist kein Versehen. Die Standortprofile und die Landkarte senden an den
Server und verlieren dabei **kein** Feld. Die Eintragsseite `eintragen.html`
würde sieben verlieren, solange die alte Fassung oben liegt, und sendet darum
nicht, sondern öffnet eine vorausgefüllte E-Mail.

⚠ **Der Endpunkt antwortet `{"ok":true}` für Felder, die er verwirft.** Seine
Liste `FELDER` ist eine Weißliste. Am 02.11. kam eine echte Probe mit `ok`
zurück, und beim Abholen stand in `angaben` genau ein Feld. Lokale Gegenprobe,
gleiche Einsendung gegen beide PHP-Fassungen: **alt 4 von 12, neu 12 von 12.**

`teile/kontrolle_felder.py` prüft das. Es hält die Feldnamen der **gebauten**
Seiten gegen die Weißliste, in beide Richtungen, und fragt dann den **Server**
nach seiner `FASSUNG`. Es fällt durch, wenn `ENDPUNKT_EINTRAGEN` gesetzt ist,
während der Server hinter der lokalen Datei liegt.

⚠ **Eine Datei im eigenen Ordner sagt nichts darüber, was oben liegt.**
Dazwischen stehen eine Mail an Levan und sein Einspielen. Die erste Fassung der
Prüfung las die lokale PHP und meldete „bestanden", während der Server noch die
alte trug.

⚠ **Ohne eigene Kennung antwortet Cloudflare mit 403.** Mit der Vorgabe von
`urllib` kam 403, dasselbe `curl` bekam 200, und die Prüfung las das als „kein
Netz". Eine Antwort ist eine Antwort: 403 heißt abgewiesen, nicht offline.

**Scharf stellen:** Sobald `kontrolle_felder.py` „Server trägt dieselbe Fassung"
meldet, `ENDPUNKT_EINTRAGEN = ENDPUNKT` setzen und neu bauen.

**Stand 02.11.2026:** Die neue `studien.php` (Fassung `2026-11-02-a`) liegt in
`LEVAN-MAIL/lieferung-02112026-studien-felder/` und ist **am 02.11. um 10:05 an
Levan gesendet**, als erste Mail des Tages, auf Peters ausdrückliches Ja in der
Sitzung Innofonds-REMOTE. Gegenprobe aus den gesendeten Elementen: 10941 B,
72893D86619A9AEC, gleich dem Lieferstand. Offen ist nur noch sein Einspielen.

### 780 Menschen standen auf der Seite und die Suche fand sie nicht

    Zeilen in forschende.html        5.395
    Personen im Suchindex            4.615   (bis 02.11.2026)
    Differenz                          780

Alle 780 haben null gezählte Belege, aber ein Autorenprofil auf m-vf.de.
`personen.py` liest drei Quellen, die `suchindex.py` nicht las: `wp_autoren.json`,
`archiv_interviews.json`, `mvf_autorenbox.json`.

⚠ **Ein Name auf einer Seite, den die eigene Suche nicht findet, ist schlimmer
als ein fehlender Name.** Aufgefallen ist es an zwei Zahlen, die nicht
zusammenpassten: Die Startseite nannte 4.615, die Liste 5.395.

`suchindex.py` trägt sie jetzt aus `personen.json` nach. Damit lesen sich beide
gegenseitig, und **die Kette muss zweimal laufen**. Sie läuft fest, weil beide
Seiten nur hinzufügen: Lauf 1 und jeder weitere geben 5.395.

### Die Prüfungen

    py kontrolle_anker.py          Sprungmarken, Ziele, mit Gegenprobe
    py teile/kontrolle_felder.py   Formularfelder gegen Weißliste UND Server
    py seiten.py --gegentest       Platzhalter und Tausenderpunkte

---

## Die Dachseite des Fachs: `fach.html` (Entwurf, 02.11.2026)

**ENTWURF. Nicht verlinkt, nicht veröffentlicht, nicht im Baulauf von
`seiten.py`.** Peter: „Bau bitte eine Testseite, die mir zeigt, wie das
aussehen könnte. Für das Fach Versorgungsforschung wäre es wichtig, eine
einzige Seite zu haben, die möglichst vieles gesamthaft darstellt.“

### Die Kette

    py fachbestand.py    zählt 13 Säulen aus 8 Beständen -> daten/fachbestand.json
    py fach.py           setzt sie in vorlage-fach.html ein -> fach.html

    py fachbestand.py --gegentest   beweist, dass pflicht() greift
    py fach.py --gegentest          beweist, dass keine Zahl von Hand dasteht

Der Stil liegt in `teile/stil-fach.css` und wird von `fach.py` in den Kopf
gehängt. ⚠ **Nicht in `stil-zusatz.css` schreiben.** Der Entwurf darf an
den veröffentlichten Seiten nichts ändern, und das wird nach jedem Bau
über die Prüfsummen von `forschende.html`, `institutionen.html`,
`index.html` und `mvf.html` nachgesehen.

### `pflicht()` statt `.get()`

⚠ **EINE VORGABE MACHT AUS EINEM FALSCHEN FELDNAMEN EINE PLAUSIBLE NULL.**
Der erste Entwurf suchte die Listen mit einer Heuristik und zählte vier
Säulen falsch: 0 rekrutierende Studien statt 265, 11 Einrichtungen statt
2.430, 0 Ausschreibungen statt 24. Nichts davon sah nach einem Fehler aus.

Darum holt `pflicht(d, *weg)` jeden Wert auf einem ausgeschriebenen Weg
und wirft `Fehlt`, wenn der Weg ins Leere führt. Drei Fallen, die dabei
sichtbar wurden und im Code stehen:

* In `foerderer.json` ist **`foerderer` eine Zahl**, die Liste heißt
  `liste`. Beide stehen nebeneinander.
* In `landkarte.json` ist **`vf_gesamt` das Zeigbare**, nicht das
  Gefundene. Gefunden sind `vf_im_register` (1.298), gesperrt sind
  `vf_nicht_zeigbar` (588). Wer sie verwechselt, schreibt „710 von 710“.
* Eine Prüfung auf **Wortbestandteile** fand in „standort“ das Wort
  „stand“ und erklärte einen Ort zum Datum. Ganze Feldnamen vergleichen.

### Zählen nach Person, nicht nach Zeichenkette

„Peter Stegmaier“ und „Dr. Peter Stegmaier“ sind zwei Zeichenketten und
ein Mensch. Über Zeichenketten gezählt kamen 43 Personen mit langer
Publikationsspanne heraus, über `personenschluessel()` aus `suchindex.py`
sind es 31. Letzteres stimmt und deckt sich mit einer zweiten, unabhängig
gerechneten Messung.

### Was die Seite über Profilpflege sagt, und was nicht

    Personen                                     5.395
    mit irgendeiner Einrichtung                  1.664
    mit DATIERTER Einrichtung                        0
    mit einer HISTORIE                               0
    publizieren bei uns über 5 Jahre                31
    publizieren bei uns über 10 Jahre               15

⚠ **WIE OFT GEWECHSELT WIRD, KÖNNEN WIR NICHT MESSEN**, und die Seite
behauptet es auch nicht:

* Die **Autorenbox** trägt die Einrichtung nur als Maildomäne
  (`bereich`, 822 von 1.303 Nennungen), und die ist um eine Position
  verschoben: Carsten Telschow bekommt im Datensatz die Adresse von
  Jonas Lohmüller. Eine verschobene Quelle beantwortet die Frage nicht.
  Das ist derselbe Fehler, der auch die Mitautorenschaft über
  Maildomänen blockiert.
* Die **DKVF-Abstracts** haben zwei Jahrgänge. Von 99 Personen in beiden
  nennen 66 eine andere Zugehörigkeit, aber die Beispiele sind fast alle
  Schreib- und Sprachvarianten desselben Hauses („Universität
  Witten/Herdecke“ gegen „Witten/Herdecke University“) oder ein Institut
  statt der Hochschule. Zwei Jahre sind zu kurz für Karrieren.

Messbar und entscheidend ist dafür: **keine einzige Einrichtungsangabe
trägt ein Datum.** Die Frage „wo war diese Person 2017?“ ist nicht falsch
beantwortet, sie ist gar nicht stellbar. Das ist ein Mangel der Bauart,
keiner der Datenmenge, und er geht durch keine weitere Quelle weg.

**Folge für das Eintragsformular:** Einrichtung als Liste mit von und
bis, das Haus zur Auswahl aus dem Register statt als freies Feld (sonst
wächst bei jeder Selbstauskunft eine Schreibweise nach), eigene Studien
und Beiträge zuordnen oder abweisen können, und Ändern statt
Überschreiben.

---

## Initialen im geschlossenen Bestand auflösen (02.11.2026)

Peter: „ich soll nur 146 Beiträge geschrieben haben? das müssen über 1000
sein“. Nachgemessen gegen die Autorenseiten auf m-vf.de:

| | Website | vorher | jetzt |
|---|---|---|---|
| Stegmaier | 385 | 146 | **326** |
| Kostev | 39 | 20 | **38** |
| Schrappe | 25 | 12 | **27** |

Schrappe liegt zwei über der Website, weil eFirst und Print **zwei DOIs
für einen Artikel** sind. Das ist kein Fehler, sondern die Zählweise des
DOI-Bestands.

### Die Regel war richtig, ihre Reichweite war falsch

„Schmidt, A.“ darf nicht mit jeder anderen Schmidt zusammenfallen. Diese
Regel bleibt. Der Fehler war, sie **global** anzuwenden, obwohl der
Bestand **geschlossen** ist: eine Zeitschrift mit bekanntem Autorenkreis
und 1.321 Autorenprofilen.

    Autorennennungen            1.747
    früher zugeordnet           1.016   (58 von 100)
    jetzt zugeordnet            1.645   (94 von 100)
    offen, weil mehrdeutig         46
    ohne Vornamen                  56

Aufgelöst wird **nur bei genau einem Kandidaten**. „M. Klein“ bleibt
offen (Martin, Matthias, Melanie), „B. Müller“ auch. Genau dafür ist die
Regel da.

Zwei Register, beide aus dem Lauf selbst plus den Autorenprofilen:

* `reg[(nachname, anfangsbuchstabe)]` für „P. Stegmaier“
* `nur_nachname[nachname]` für „et al. Schrappe“, das **gar keinen**
  Vornamen trägt und zwölfmal vorkommt

⚠ **DAS REGISTER MUSS DIE AUTORENPROFILE ENTHALTEN.** Ohne sie kannte der
Lauf nur, wer schon mit vollem Vornamen belegt war, und löste 449 statt
678 auf. Matthias Schrappe blieb bei 12.

### Scheinpersonen, und wie sie sich selbst am Leben hielten

„et al. Kostev“ wurde zu einer Person **„Et Kostev“** mit drei Beiträgen.
24 solche Einträge gab es. Sie standen nicht nur falsch in der Liste, sie
machten echte Namen künstlich mehrdeutig: „E. Neugebauer“ hatte drei
Kandidaten, zwei davon Schrott.

⚠ **DIE WECHSELSEITIGE KETTE TRÄGT AUCH FEHLER.** Es genügte nicht, sie
in `teile_namen()` abzuweisen. `personen.py` schrieb sie nach
`personen.json`, `suchindex.py` trug sie von dort nach, und `personen.py`
las sie im nächsten Lauf wieder daraus. Der Filter muss **an beiden
Enden** stehen, sonst hält sich der Fehler selbst am Leben.

Auch die verdrehten Schreibweisen gehören in `VORSATZ_WEG`: neben
„et al. Schrappe“ steht im Bestand „et. al Schrappe“, mit dem Punkt
hinter „et“. Die eine Fassung wurde abgefangen, die andere wurde zur
Person.

### Was offen bleibt

Bei Stegmaier zählen wir 326, die Website 385. Die rund 60 fehlenden
Stücke tragen im Bestand keine maschinell lesbare Autorenangabe. Der
WordPress-Bestand hilft dabei nicht weiter: Von seinen 1.528 Datensätzen
haben nur 636 einen Zitationstext und 698 gar kein Jahr. Über 1.000
Beiträge weist ihm auch seine eigene Autorenseite nicht zu.

---

## Das Dach-Band auf wissen.m-vf.de (02.11.2026)

Peter: „Auf der Startseite muss klar werden, dass ‚Wissen‘ mehr ist als
nur ein hub von 15." Entschieden ist: **wissen.m-vf.de trägt das Dach**,
nicht studien.m-vf.de.

    py dachband.py             erzeugen und in den Hub einsetzen
    py dachband.py --zeigen    nur erzeugen
    py dachband.py --pruefen   Marken und Standdatum
    py dachband.py --gegentest beweisen, dass die Prüfung greift

Die Quelle ist `daten/fachbestand.json`, der feste Text steht in
`vorlage-dach-band.html`, das Ziel ist
`../versorgungsforschung-portal/index.html` zwischen zwei Marken. Beim
ersten Lauf wird eingefügt, danach immer ersetzt.

### Warum die Zahlen festgeschrieben sind

⚠ **EINE KETTE ÜBER PROJEKTGRENZEN REISST, UND SIE REISST LEISE.** Am
selben Tag hat genau das 281 Profillinks gekostet: `personen.py` las die
Autorenprofile aus dem Arbeitsordner der Archiv-Sitzung, die Datei war
einen Moment nicht da, und die Seite behauptete danach „Kein MVF-Profil".

Darum steht das Band fest in `index.html`, mit sichtbarem Standdatum.
Eine Zahl, die ihr Alter nennt, ist besser als eine, die stillschweigend
nicht mehr stimmt. `--pruefen` meldet ab 60 Tagen.

### ⚠ Erst `fachbestand.py`, dann `dachband.py` (02.12.2026)

**`py dachband.py` allein darf nicht laufen.** Es liest nur
`daten/fachbestand.json` und setzt als Standdatum **heute** ein. Ist die
Quelldatei alt, schreibt das Band alte Zahlen unter ein frisches Datum.
Vor diesem Fall soll das sichtbare Standdatum schützen.

Gemessen am 02.12.2026 mit `--zeigen`, bei einer Quelldatei vom
02.11.2026:

| Zahl | stand im Hub | hätte das Skript gesetzt |
|---|---|---|
| neue Arbeiten, täglich | 649 | 479 |
| Studien der Hubs | 6.877 (20 Hubs) | 5.672 (**15** Hubs), beides falsch: die Zahl aus altem Bestand, das Wort verdrahtet |
| Forschende | 5.373 | 5.355 |
| Ausschreibungen | 27 | 25 |
| Zulassungsverfahren | 147 | 134 |
| Summe | 19.372 | 17.964 |
| Stand | 2. November | **2. Dezember** über Zahlen vom 2. November |

Die Zahlen im Hub sind also fortgeschrieben worden, `fachbestand.json`
aber nicht. Die Reihenfolge ist darum:

    py fachbestand.py    erst neu zählen
    py dachband.py       dann einsetzen

**Woran es auffiel:** an der Hubzahl. Das Band im Hub sagte 20 Hubs, das
neu gebaute 15. Wer nur auf die Summe sieht, hält 17.964 gegen 19.372
für einen Zählunterschied.

Berichtigt am 02.12.2026: Die Hubzahl zeigte **keinen** alten
Datenstand. Sie stand fest verdrahtet in `fachbestand.py` und
`dachband.py` und hätte auch nach einem frischen Datenbau 15 gesagt. Das
Signal war also richtig und die Erklärung falsch, und das ist der
gefährlichere der beiden Fehler: Eine Zahl, die aus einem alten Bestand
kommt, heilt beim nächsten Bau von selbst. Eine verdrahtete heilt nie.
Welche von beiden man vor sich hat, sagt nur ein Blick in den Code.

### Die Hubzahl wird gerechnet, nicht eingetippt (02.12.2026)

Die **15** im Band war kein alter Datenstand, sondern eine feste
Zeichenkette an zwei Stellen:

| Stelle | stand da | steht jetzt da |
|---|---|---|
| `fachbestand.py`, `f_hubs()` | `"aus 15 Themen-Hubs"` | gezählte Hub-Adressen im Suchindex |
| `dachband.py`, `KURZ["hubs"]` | `"Studien der 15 Hubs"` | `kurz()` liest die Zahl aus dem Nebentext der Säule |

Am 02.11.2026 war die 15 **richtig**: Der Suchindex kannte an dem Tag
genau 15 Hub-Adressen, nachgezählt über das Feld `u`. Dann kamen vom 11.
bis 13.11.2026 fünf Indikations-Hubs dazu, `hubbezug.PORTALE` führt
seither 20, und die beiden Zeichenketten blieben stehen. Dieselbe Lehre
wie bei `count=200` in der Newsletterkette: Eine Zahl, die einmal
gestimmt hat, ist dadurch nicht geschützt.

`kurz()` bricht ab, wenn im Nebentext der Hub-Säule keine Zahl steht,
statt eine Beschriftung ohne Zahl zu schreiben. `KURZ["hubs"]` heißt nur
noch „Studien der Hubs" und greift allein im Fall „Quelle fehlt", wo es
auch keinen Nebentext gäbe.

### Was am 02.12.2026 tatsächlich nachgezogen wurde

Reihenfolge, und keine davon braucht Netz oder kostet etwas:

    git pull --ff-only in 19 Hub-Klonen   nicht in versorgungsforschung-portal,
                                          dort arbeitete eine andere Sitzung
    py suchindex.py                       -> daten/suchindex-hubs.json
    py fachbestand.py                     -> daten/fachbestand.json

Vorher waren alle 20 Klone hinter dem Live-Stand, 9.389 gegen 9.512
Archivzeilen. Nach dem Nachziehen zählen die Klone genau die 9.512 des
Live-Stands, und `suchindex.py` führt sie zu **9.134** Einträgen zusammen
(eine PMID in mehreren Hubs wird einmal aufgenommen).

Damit trägt das Band nicht mehr weniger als vorher, sondern mehr:

| Zahl | Stand 2. November | Stand 2. Dezember |
|---|---|---|
| neue Arbeiten, täglich | 649 | 655 |
| Studien der Hubs | 6.877 (20) | 9.134 (**20, gerechnet**) |
| Forschende | 5.373 | 5.355 |
| Institutionen | — | 2.430 |
| Summe | 19.372 | **21.617** |

Die 5.355 Forschenden sind kein Rückschritt, sondern dieselbe
Zusammenführung mit 686 gelösten Initialen. Geschrieben ist das Band
damit noch **nicht**: `index.html` lag am 02.12.2026 bei einer anderen
Sitzung, und zwei Sitzungen schreiben nicht in dieselbe Datei.

⚠ **Die eigentliche Ursache ist noch nicht versioniert.** Der Nachtrag
der fünf Hubs in `hubbezug.py` steht als Änderung im Arbeitsbaum, nicht
in einem Commit. Ohne ihn baut `suchindex.py` wieder 15 Hubs, und die
gerechnete Zahl rechnet dann wahrheitsgemäß 15.

### Ein verlorenes Band kommt aus Git, nicht aus dem Skript

Am 01.12.2026 hat Commit `52f0e52` den ganzen Block entfernt, weil die
Datei neu geschrieben statt gepatcht wurde. 98 insertions gegen 95
deletions bei einer Änderung von „sieben" auf „acht Datenbanken" waren
der Hinweis, den niemand gelesen hat. Die Warnung „NICHT VON HAND
AENDERN" stand im entfernten Block selbst, also dort, wo sie nach dem
Entfernen nicht mehr zu finden war.

Der Rückbau am 02.12.2026 lief **nicht** über `py dachband.py`, sondern
byte-genau aus `52f0e52^`, eingesetzt mit `einsetzen()` aus dem
Hausskript, damit dessen Marken-Prüfungen greifen:

    band = git show 52f0e52^:index.html, Block zwischen den Marken
    dachband.einsetzen(band)

Ergebnis 92 insertions, 0 deletions, Länge genau Block plus zwei
Leerzeilen. Gegengeprüft auf beides: die Marken und `19.372` müssen
dastehen, `17.964` und „Stand 2. Dezember" dürfen nie.

Das Skript arbeitet dabei richtig: es baut aus seiner Quelle. Ist diese
Quelle nicht der neueste Stand, liefert Git die besseren Zahlen.

### Die Kette laeuft werktags mit (05.12.2026)

Peter am 05.12.2026: „Ja, einbauen."

    py dachband_taeglich.py           bauen, pruefen, committen, pushen
    py dachband_taeglich.py --probe   bauen und pruefen, nichts ausliefern

Das Skript holt erst das Portal, nimmt den Fingerabdruck, baut
`suchindex.py`, `fachbestand.py`, `dachband.py` und liefert aus. Es wird
von `knowledge-hubs/scripts/morgenmeldung.py` aufgerufen, werktags um
08:00, als vierter Abschnitt.

⚠ **Die Reihenfolge ist nicht beliebig.** Die Kette liest die Hub-Klone,
und die zieht `klon_wache.py --nachziehen` eine Zeile vorher nach.
Umgekehrt baute sie das Band aus dem Stand von gestern.

⚠ **Gepusht wird nur, wenn die Wache es erlaubt.** Schlaegt
`band_umfeld_pruefen.py --nachher` an, bleibt alles liegen, der Schritt
gibt 1 zurueck, und im Betreff der Morgenmeldung steht „Dach-Band nicht
gebaut". Gefaehrlich ist nicht der alte Stand, den nennt das sichtbare
Standdatum ohnehin, sondern dass niemand davon erfaehrt.

Committet werden genau zwei Dateien, einzeln genannt: `index.html` und
`teile-dach-band.html`. Nie `git add -A`, der Arbeitsbaum des Portals
traegt staendig fremde und unversionierte Dateien, und das Repo ist
oeffentlich.

### Zwei Fehler, die der erste Lauf gezeigt hat

**„Nichts getan" darf nicht zurueckkehren.** Die Wache meldet, wenn sich
das Band in diesem Lauf nicht geaendert hat. Mein Code kehrte daraufhin
zurueck, ohne zu committen. Dann liegt eine geschriebene, aber nicht
ausgelieferte Aenderung im Klon, und kein spaeterer Lauf holt sie nach:
Er faende die Datei ja schon so vor. Was auszuliefern ist, sagt
`git status`, nicht die Wache.

**Ein rotes Wort ohne Grund stumpft ab.** Die Wache schrieb
„GESCHEITERT: Das Band ist unveraendert" in eine Meldung, in der nichts
gescheitert war. Wer das eine Woche liest, liest es nicht mehr, und dann
faellt auch das echte GESCHEITERT nicht auf. Dafuer gibt es
`--unveraendert-ok`, und zwar nur fuer diesen einen Punkt. Gemessen:
ohne den Schalter Rueckgabewert 1, mit ihm 0, jede andere Abweichung
bleibt ein Fehler. Aus demselben Grund sagt der Schlusssatz jetzt „Band
unveraendert" statt „Band geschrieben", wenn nichts geschrieben wurde.
Eine Wache, deren letzter Satz nicht stimmt, laesst an allem zweifeln,
was darueber steht.

### Belegen, dass nur das Band angefasst wurde (03.12.2026)

    py teile/band_umfeld_pruefen.py --vorher    Fingerabdruck nehmen
    py dachband.py                              Band schreiben
    py teile/band_umfeld_pruefen.py --nachher   vergleichen

`einsetzen()` ersetzt per Index und kann anderes gar nicht treffen. Das
ist eine Zusicherung des Codes, kein Messwert. Das Skript macht daraus
einen: Es nimmt einen SHA-256 über alles, was **vor** und **nach** den
beiden Marken steht, und vergleicht ihn hinterher. Darin liegen alle
Rubriken, alle Quellen und die Methoden-Rubrik. Ändert sich dort ein
Byte, war es nicht das Band.

Es prüft in beide Richtungen, und die zweite ist die, an die man nicht
denkt: Bleibt das Band unverändert, meldet es „der Lauf hat nichts
getan". Eine Prüfung, die einen ausgefallenen Lauf bestätigt, ist
schlimmer als keine. Gegengetestet am 03.12.2026, indem `--nachher` ohne
Lauf dazwischen aufgerufen wurde: Umfeld in Ordnung, Band unverändert,
Rückgabewert 1.

Kennzahlen am 03.12.2026, vor dem Schreiben: 11 Rubriken, 90 Quellen,
Methoden-Rubrik einmal, die drei berichtigten Adressen je einmal. Der
Fingerabdruck liegt in `teile/band_umfeld.json`.

### Zwei Zählfallen auf einer Datei (03.12.2026)

Dieselbe Zahl, vier Wege, drei Ergebnisse, alle an derselben
`index.html` gemessen:

| Weg | Rubriken | Quellen |
|---|---|---|
| `u:"http` im Text | 11 | **89** |
| `u:['"]http` im Text | 11 | 90 |
| JScript, `A.length` | **12** | **91** |
| JScript, besetzte Plätze | 11 | 90 |

**Falle eins, die Anführungszeichen.** Der erste Zähler suchte `u:"http`.
Die DOAJ-Quelle steht in einfachen, weil ihre Adresse selbst doppelte
enthält, `%22` in der Suchanfrage. Zwei Sitzungen hatten dieselbe Datei
vor sich und kamen auf 89 und auf 90.

Nachgetragen am 03.12.2026, nach der Gegenmessung der Sitzung „Portal
Augenheilkunde": **Die Anführungszeichen sind innerhalb derselben Zeile
gemischt.** Dieselbe DOAJ-Quelle trägt `c:"openaccess"` in doppelten und
`u:'https://...'` in einfachen. Deren Zähler suchte `{c:"` und kam
deshalb richtig heraus, nicht weil er robuster war, sondern weil er ein
Feld traf, an dem die Falle noch nicht zugeschlagen hatte. Ein Zähler
ist also nicht geprüft, solange er nur auf einem Feld gemessen wurde.

**Falle zwei, das Komma vor der Klammer.** Beide Arrays enden auf
`},\n];`. JScript, die alte Engine von Windows, zählt dieses letzte
Komma als weiteres, leeres Element. Der Parser, der die erste Falle
auflöst, bringt also seine eigene mit. Gezählt werden darum die
besetzten Plätze, nicht `length`.

Die Wache zählt seither am geparsten Objekt und sagt in ihrer Meldung,
welchen Weg sie genommen hat. Ist `cscript` nicht zu haben, fällt sie
**nicht still** auf den Text zurück, sondern schreibt dazu, dass ihre
Zahlen an Anführungszeichen vorbeizählen können.

**Und dieselbe Zeile zählt in zwei Engines verschieden.** JScript auf
`cscript` ist ES3 und zählt das Komma vor der schließenden Klammer als
Element. V8 im Browser folgt ES5 und zählt es nicht. Wer `length` in der
Browserprüfung richtig bekommt, hat damit keine Zusicherung für die
Wache, die auf `cscript` läuft. Darum zählt sie die besetzten Plätze.
Das ist in beiden Engines dasselbe Ergebnis.

Die Lehre ist nicht „Parser statt Textmuster". Beide Wege haben eine
Falle, und keine der beiden hätte eine Prüfung gemeldet. Aufgefallen ist
es, weil zwei Wege nebeneinander liefen und sich um genau eins
unterschieden. Ein Unterschied von eins zeigt auf ein Randelement, ein
Unterschied von vielen auf die Mitte.

### Der Bandlauf vom 03.12.2026

    py teile/band_umfeld_pruefen.py --vorher
    py dachband.py
    py teile/band_umfeld_pruefen.py --nachher

Ergebnis: `index.html` 4 insertions, 4 deletions, also nur das Band.
Außerhalb der Marken kein Byte geändert, 11 Rubriken, 90 Quellen,
Methoden-Rubrik einmal, die drei berichtigten Adressen je einmal. Summe
19.383 auf 21.742, Stand 2. November auf 3. Dezember 2026.

Vier insertions gegen vier deletions sind der Gegensatz zum 01.12.2026,
wo 98 gegen 95 standen. Diese beiden Zahlen sagen mehr über einen Patch
als jede Beschreibung.

### Die Regeln des Hub-Repos, die dabei gelten

Aus dessen `CLAUDE.md`, und sie sind keine Förmlichkeiten:

* **Kein JavaScript im Band.** Das gesamte Skript des Hubs liegt in
  einem inline-Block. Ein Syntaxfehler lässt die Seite **leer** stehen,
  weil Kacheln und Studien per JS erzeugt werden.
* **Keine zweite Schrift, kein Gold als Fließtext, keine eigenen
  Farbwerte.** Das Band nimmt nur die Tokens (`--brand`, `--card`,
  `--line`), darum stimmen heller und dunkler Modus ohne Zutun.
* **Live prüfen nur mit Cache-Buster**, sonst kommt die alte Fassung.

### Zwei Dinge, die beim Bauen fast schiefgingen

**`auto-fit` bei vier Karten ergibt 3 + 1.** Die vierte stand allein in
einer leeren Reihe. Jetzt feste Stufen: vier ab 1080 px, sonst zwei, auf
dem Telefon eine.

⚠ **DIE MARKENNAMEN DÜRFEN IM ERKLÄRTEXT NICHT AUSGESCHRIEBEN STEHEN.**
Die erste Fassung der Vorlage tat es, damit standen beide Namen zweimal
in `index.html`. Gerettet hat nur, dass die ganze Marke länger ist als
der bloße Name. `--pruefen` zählt deshalb jetzt beides.

### Was am Kopf geändert wurde

    Augenbraue   KNOWLEDGE-HUB  ->  KNOWLEDGE-HUB · DAS FACH
    Untertitel   Ein Zugang zu allen wichtigen Datenbanken
                 ->  Das ganze Fach an einer Stelle, nicht eines von
                     fünfzehn Themen

Der Untertitel stammte aus Marianns Entwurf. Peter hat die Änderung am
02.11.2026 ausdrücklich freigegeben.

---

## Die Hubzahl wird gerechnet (`hubzahl.py`, 22.12.2026)

Am 22.12.2026 standen auf den ausgelieferten Seiten **drei verschiedene
Hubzahlen** nebeneinander, und keine stimmte mehr:

| Wo | Was dort stand | Gezaehlt |
|---|---|---|
| wissen.m-vf.de, Dach-Band | „die anderen vierzehn Hubs" | 21 |
| studien.m-vf.de, jede Seite | „Studien der 15 Knowledge-Hubs" | 20 im Index |
| studien.m-vf.de, Traegerteil | „Die 15 Knowledge-Hubs" | 22 |

Jede war richtig, als der Satz geschrieben wurde. Danach kamen Hubs
dazu, und die Zahl ist still veraltet, weil sie als Wort im Text stand
und nicht als Messung.

### Die Quelle

```
py hubzahl.py              die Zahlen nennen
py hubzahl.py --gegentest  beweisen, dass die Waechter greifen
```

Ein Hub ist ein Ordner unter `Claude-Daten` mit einer `portal.json`.
Dieselbe Datei setzt in der Portal-Vorlage `{{SLUG}}` und benennt in
`mvf-datenschaubild` die Grafikbaender. Wer einen Hub anlegt, legt sie
an.

`alle()` zaehlt alle Hubs, den Versorgungsforschungs-Hub eingerechnet.
`andere()` zaehlt die daneben. Zwei Waechter, beide mit Gegentest:
unter 15 Ordnern bricht der Lauf ab (ein Rechner ohne die Hub-Ordner
schriebe sonst „die anderen 0 Hubs" auf die Startseite), und fehlt
`versorgungsforschung-portal` in der Liste, stimmt auch „die anderen"
nicht.

⚠ **Nicht `hubbezug.py` fragen.** Dort steht eine von Hand gepflegte
Aufzaehlung `PORTALE` mit Anzeigenamen. Sie ist dort noetig, aber sie
ist **nicht** die Quelle fuer die Anzahl: Am 22.12.2026 fehlten ihr
`landmark-portal` und `schlaf-portal`, beide seit Wochen live.

### Wo die Zahl jetzt herkommt

* `dachband.py` setzt `{{ANDERE_HUBS}}` aus `hubzahl.andere()` und
  `{{FESTE}}` aus `len(saeulen) - len(TAEGLICH)`. Die Fusszeile sagt,
  die uebrigen Zahlen stuenden fest, und muss sie deshalb zaehlen.
* `seiten.py` setzt den Traegerteil aus `hubzahl.alle()`.
* Wo die Zahl nichts aussagte, faellt sie weg: „Studien der
  Knowledge-Hubs" statt „Studien der 15 Knowledge-Hubs", im Geruest
  und in der Suchzeile. **Eine Zahl, die nichts traegt, ist nur eine
  Zahl, die veralten kann.**

### Auch das Entwurfspapier zaehlt

`fach.py` setzt `{{THEMEN_HUBS}}` aus `hubzahl.andere()`. In
`_vorlage-fach.html` stand „die vierzehn Themen-Hubs". `fach.html` ist
ein Entwurf, nicht verlinkt und nicht beworben, aber ausgeliefert, und
eine falsche Zahl auf einer Seite, die niemand prueft, faellt eben
niemandem auf.

---

## ⚠ `seite.py` und `seiten.py` streiten um `index.html`

Beide schreiben dieselbe Datei:

* `seiten.py` baut acht Seiten, darunter `index.html`, die Startseite
  mit den Kacheln **und dem Grafikband**.
* `seite.py` schreibt die Kartenseite nach `index.html` **und** nach
  `landkarte.html`. Der Kommentar dort stammt aus der Zeit, als die
  Karte die Startseite war.

Wer die Kette aus diesem MANUAL der Reihe nach laeuft, bekommt die
**Kartenseite** als Startseite, und das Grafikband ist weg. Live liegt
seit dem 21.12.2026 die Kacheln-Startseite, also die Fassung von
`seiten.py`.

**Behoben am 22.12.2026.** Peter: „Ja, aendern." `seite.py` schreibt
seitdem **nur noch `landkarte.html`**. Die Startseite gehoert allein
`seiten.py`, und die Reihenfolge der Kette ist damit gleichgueltig.

Dazu eine Wache am Ende von `seite.py`: Traegt `index.html` kein
`band-landkarte.svg` mehr, sagt das Skript es und gibt 1 zurueck. Wer
die Startseite kuenftig doch ueberschreibt, erfaehrt es im selben Lauf
und nicht erst live.

Der alte Fehler, zum Nachlesen: Am 22.12.2026 hat ein Lauf nach diesem
MANUAL die Startseite ueberschrieben und das Band entfernt. Gemerkt nur,
weil die Gegenprobe nach `band-landkarte.svg` suchte und 0 fand.
