# Schwarzfahrer im Schweizer ÖV

**ZHAW, CAS Information Engineering, Scripting: Gruppe 05 (SC02_Gruppe_05)**

## Team

- Dominik Erbsland
- Joel Liechti

## Background

Schwarzfahren verursacht den Schweizer ÖV-Unternehmen jedes Jahr Einnahmeverluste. Kontrollen sind aufwändig, und das Personal kann nicht überall gleichzeitig sein. PostAuto hat Schwarzfahrer erfasst. Diese Fälle sind bisher nicht systematisch auf konkrete Linien, Haltestellen und Fahrten abgebildet.

## Business Case

Ziel der Analyse ist es, die erfassten Schwarzfahrer auf Zug- und Busverbindungen zu mappen. Daraus entstehen Statistiken, die zeigen, auf welchen Linien, Strecken, Haltestellen und zu welchen Zeiten Schwarzfahren besonders häufig vorkommt.

Diese Auswertung kann Kontrollen gezielter planen und die Einsatzplanung des Kontrollpersonals unterstützen.

Zusätzlich sollen verschiedene Metriken berechnet werden:

- Linien und Verbindungen mit den meisten Schwarzfahrern
- Verteilung nach Wochentag und Tageszeit
- Vergleich von Bus und Zug

## Datasets

- Schwarzfahrerdaten aller Schweizer Verkehrsunternehmen (eigener Datensatz, nicht öffentlich)
- Liste der Transportunternehmen mit Code und Kürzel (vom Datenlieferanten, direkt in Notebook 1 übernommen)
- [Haltestelle / Haltekante](https://opendata.swiss/en/dataset/haltestelle-haltekante)
- [Fahrplan 2026 (GTFS)](https://ckan.opendata.swiss/de/dataset/fahrplan-2026-gtfs2020/resource/78c47ea6-2da7-4be2-9f7c-8409db436e81)

**Alternative Quelle (noch offen, ob wir sie statt GTFS verwenden):**

- [Swiss Public Transport API](https://transport.opendata.ch) (`transport.opendata.ch`): kostenlose JSON-API ohne Schlüssel für Haltestellen (`/locations`), Verbindungen (`/connections`) und Abfahrten (`/stationboard`). Sie ist einfacher einzurichten als GTFS, liefert aber nur den aktuellen Fahrplan und hat ein Fair-Use-Limit.

Die PostAuto-Rohdaten gehören nur ins Repository, wenn sie anonymisiert sind und die Weitergabe mit der Datenquelle geklärt ist.

## Daten lokal bereitstellen

Die Kontrolldaten (44 Excel-Dateien von Januar 2023 bis Oktober 2026) enthalten Geburtsdaten und sind deshalb **nicht im Repository**. Sie werden separat als `schwarzfahrerdaten_complete.zip` abgegeben.

Das Zip direkt in den Ordner `data/raw/` entpacken. Danach muss es so aussehen:

```
data/raw/schwarzfahrerdaten/2023/ASP_062023.XLSX
data/raw/schwarzfahrerdaten/2024/...
data/raw/schwarzfahrerdaten/2025/...
data/raw/schwarzfahrerdaten/2026/...
```

Achtung: Windows schlägt beim "Alle extrahieren" einen zusätzlichen Unterordner `schwarzfahrerdaten_complete` vor. Diesen im Pfad entfernen, damit nur `data\raw` übrig bleibt. Fehlt der Ordner `schwarzfahrerdaten`, bricht Notebook 1 mit einer Fehlermeldung ab.

Das erste Einlesen dauert rund 5 Minuten. Notebook 1 speichert danach eine Zwischendatei `data/processed/controls_raw.csv` und liest beim nächsten Mal nur noch diese. Kommen neue Excel-Dateien dazu, diese Zwischendatei löschen.

Die Haltestellendaten lädt Notebook 1 beim ersten Lauf selbst herunter und speichert sie in `data/raw/`.

## Notebooks ausführen

1. `scripts\setup.ps1` ausführen (virtuelle Umgebung, Pakete, Output-Filter).
2. `schwarzfahrerdaten_complete.zip` wie oben nach `data/raw/` entpacken.
3. Die Notebooks in VS Code der Reihe nach öffnen, Kernel `.venv` wählen und "Run All":

| Notebook | Inhalt |
|---|---|
| `01_daten_laden.ipynb` | Daten laden, prüfen, bereinigen, Haltestellen zuordnen, Ergebnis als CSV speichern |
| `02_analyse.ipynb` | Kennzahlen berechnen und als CSV speichern |
| `03_darstellung.ipynb` | Überblicksdiagramm, Zeitraster, Jahrgänge und Heatmap auf der Karte |
| `04_bericht.ipynb` | Business Case: Einleitung, Daten, Vorgehen, Ergebnisse, Grenzen, Fazit |

Jedes Notebook liest die Dateien, die das vorherige in `data/processed/` gespeichert hat.

## Projektstruktur

```
data/raw/         Rohdaten (Excel nur lokal, Haltestellen werden heruntergeladen)
data/processed/   Ergebnisse der Notebooks (nicht im Repo)
notebooks/        die vier Notebooks
scripts/          Setup für virtuelle Umgebung und Output-Filter
```

## Codes in den Kontrolldaten

- **Geschlecht (`GENDER`):** 1 = Frau, 2 = Mann, 3 = andere (Angabe des Datenlieferanten).
- **Unternehmen (`DRIVING_COMPANY`):** Code laut Liste der Transportunternehmen vom Datenlieferanten, zum Beispiel 11 = SBB, 490 = ZVV, 500 = SBB (Thun, Brig, Interlaken). Codes, die nicht in der Liste stehen, benennt Notebook 1 mit dem Kürzel aus den Haltestellendaten. 801 = PostAuto haben wir von Hand ergänzt.
