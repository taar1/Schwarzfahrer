# Schwarzfahrer im Schweizer ÖV

**ZHAW, CAS Information Engineering, Scripting: Gruppe 05 (SC02_Gruppe_05)**

## Team

- Dominik Erbsland
- Joel Liechti

## Background

Schwarzfahren verursacht den Schweizer ÖV-Unternehmen jedes Jahr Einnahmeverluste. Kontrollen sind aufwändig, und das Personal kann nicht überall gleichzeitig sein. Die Schweizer Verkehrsunternehmen erfassen jeden Fall, bei dem jemand ohne gültiges Ticket angetroffen wird. Diese Fälle sind bisher nicht systematisch nach Haltestellen, Strecken und Zeiten ausgewertet.

## Business Case

Ziel der Analyse ist es, die erfassten Fälle von Januar 2023 bis Oktober 2026 (rund 3,8 Millionen) den Haltestellen zuzuordnen und auszuwerten. Daraus entstehen Statistiken, die zeigen, an welchen Haltestellen, auf welchen Strecken und zu welchen Zeiten Schwarzfahren besonders häufig vorkommt.

Diese Auswertung kann Kontrollen gezielter planen und die Einsatzplanung des Kontrollpersonals unterstützen.

### Berechnete Kennzahlen:

- Haltestellen und Strecken mit den meisten Fällen (mit Heatmap auf der Karte)
- Verteilung nach Wochentag und Tageszeit
- Verlauf pro Monat
- Vergleich von Bus, Tram / Metro und Zug (Verkehrsmittel über die Starthaltestelle bestimmt)
- Fälle nach Verkehrsunternehmen und nach Grund
- Geschlecht, Altersgruppe und Jahrgang der erfassten Personen

## Datasets

- Schwarzfahrerdaten aller Schweizer Verkehrsunternehmen (eigener Datensatz, nicht öffentlich)
- Liste der Transportunternehmen mit Code und Kürzel (vom Datenlieferanten, direkt in Notebook 1 übernommen)
- [Haltestelle / Haltekante](https://opendata.swiss/en/dataset/haltestelle-haltekante): Koordinaten aller Haltestellen, damit wir die Fälle auf der Karte zeigen können
- [OpenStreetMap](https://www.openstreetmap.org): Kartenhintergrund für die Heatmap

## Projekt aufsetzen

### Voraussetzungen

- Python 3.12 (getestet mit 3.12.10)
- VS Code mit den Erweiterungen "Python" und "Jupyter"
- Internetverbindung (die Karte in Notebook 3 lädt den Kartenhintergrund von OpenStreetMap)

### Schritt 1: Zip-Dateien entpacken

Die Abgabe besteht aus fünf Zip-Dateien:

- `SC02_Gruppe_05_01_daten_laden.zip`
- `SC02_Gruppe_05_02_analyse.zip`
- `SC02_Gruppe_05_03_darstellung.zip`
- `SC02_Gruppe_05_04_bericht.zip`
- `SC02_Gruppe_05_daten.zip` (Kontrolldaten, Haltestellen, Kennzahlen und diese Anleitung als PDF)

Alle fünf in **denselben leeren Ordner** entpacken. Dieser Ordner ist der Projektordner. Die Dateien landen dabei von selbst an der richtigen Stelle. Danach sieht der Projektordner so aus:

```
Projektordner/
  notebooks/
    01_daten_laden.ipynb
    02_analyse.ipynb
    03_darstellung.ipynb
    04_bericht.ipynb
  data/
    raw/
      schwarzfahrerdaten/2023/ ... 2026/    (44 Excel-Dateien mit den Kontrolldaten)
      haltestelle_haltekante.csv            (Haltestellen mit Koordinaten)
    processed/
      faelle_*.csv                          (Kennzahlen aus Notebook 2)
  requirements.txt
  README.pdf
```

Achtung: Windows schlägt beim "Alle extrahieren" einen zusätzlichen Unterordner mit dem Namen der Zip-Datei vor. Diesen Namen im Zielpfad entfernen, damit die Ordner `notebooks` und `data` direkt im Projektordner liegen. Sonst findet Notebook 1 die Daten nicht und bricht mit einer Fehlermeldung ab.

### Schritt 2: Python-Umgebung einrichten

Im Projektordner ein Terminal öffnen (unter Windows PowerShell) und diese zwei Befehle ausführen:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Unter macOS und Linux heisst der zweite Befehl `.venv/bin/python -m pip install -r requirements.txt`.

### Schritt 3: Notebooks ausführen

1. Den Projektordner in VS Code öffnen.
2. Das Notebook `notebooks/01_daten_laden.ipynb` öffnen, oben rechts den Kernel `.venv` wählen und "Run All" ausführen.
3. Dasselbe mit den Notebooks 02, 03 und 04 in dieser Reihenfolge wiederholen.

| Notebook | Inhalt |
|---|---|
| `01_daten_laden.ipynb` | Daten laden, prüfen, bereinigen, Haltestellen zuordnen, Ergebnis als CSV speichern |
| `02_analyse.ipynb` | Kennzahlen berechnen und als CSV speichern |
| `03_darstellung.ipynb` | Überblicksdiagramm, Monatsverlauf, Bus und Zug, Zeitraster, Jahrgänge und Heatmap auf der Karte |
| `04_bericht.ipynb` | Business Case: Einleitung, Daten, Vorgehen, Ergebnisse, Grenzen, Fazit |

Jedes Notebook liest die Dateien, die das vorherige in `data/processed/` gespeichert hat.

Hinweise:

- Notebook 1 braucht beim ersten Lauf rund 5 Minuten, weil es 44 Excel-Dateien einliest. Das Ergebnis speichert es als Zwischendatei `data/processed/controls_raw.csv`. Bei einem erneuten Lauf liest es nur noch diese Datei und ist deutlich schneller.
- Die Notebooks 3 und 4 laufen auch ohne die Notebooks 1 und 2, weil die Kennzahlen (`faelle_*.csv`) in der Daten-Zip schon enthalten sind.
- Die abgegebenen Notebooks enthalten bereits alle Ergebnisse (Diagramme und Karte). Ausführen ist nur nötig, um den Ablauf selbst nachzuvollziehen.

## Codes in den Kontrolldaten

- **Geschlecht (`GENDER`):** 1 = Frau, 2 = Mann, 3 = andere (Angabe des Datenlieferanten).
- **Unternehmen (`DRIVING_COMPANY`):** Code laut Liste der Transportunternehmen vom Datenlieferanten, zum Beispiel 11 = SBB, 490 = ZVV, 500 = SBB (Thun, Brig, Interlaken). Codes, die nicht in der Liste stehen, benennt Notebook 1 mit dem Kürzel aus den Haltestellendaten. 801 = PostAuto haben wir von Hand ergänzt.
