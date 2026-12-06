"""Erstellt alle Zip-Dateien für die Abgabe im Ordner abgabe/.

Aufruf (im Projektordner):
    .venv\\Scripts\\python scripts\\abgabe.py

Ergebnis:
    abgabe/SC02_Gruppe_05_01_daten_laden.zip   (Notebook 1)
    abgabe/SC02_Gruppe_05_02_analyse.zip       (Notebook 2)
    abgabe/SC02_Gruppe_05_03_darstellung.zip   (Notebook 3)
    abgabe/SC02_Gruppe_05_04_bericht.zip       (Notebook 4)
    abgabe/SC02_Gruppe_05_daten.zip            (Daten und weitere Informationen)
"""
import json
import subprocess
import zipfile
from pathlib import Path

import mistune

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "abgabe"
PREFIX = "SC02_Gruppe_05"

NOTEBOOKS = ["01_daten_laden", "02_analyse", "03_darstellung", "04_bericht"]

# Moodle erlaubt höchstens 1 GB pro Datei
MAX_BYTES = 1024 ** 3


def has_outputs(notebook_path):
    # Prüft, ob im Notebook mindestens eine Zelle ein Ergebnis (Output) hat
    with open(notebook_path, encoding="utf-8") as f:
        notebook = json.load(f)
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code" and cell.get("outputs"):
            return True
    return False


def find_browser():
    # Chrome oder Edge werden gebraucht, um die README als PDF zu drucken
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    return None


def readme_to_pdf(pdf_path):
    # README.md in HTML umwandeln und mit dem Browser (ohne Fenster) als PDF drucken
    browser = find_browser()
    if browser is None:
        return False
    markdown = (ROOT / "README.md").read_text(encoding="utf-8")
    body = mistune.create_markdown(plugins=["table"])(markdown)
    style = ("body { font-family: Arial, sans-serif; font-size: 11pt; line-height: 1.4; } "
             "table { border-collapse: collapse; } td, th { border: 1px solid #999; padding: 4px 8px; } "
             "code, pre { background: #f2f2f2; font-size: 10pt; } pre { padding: 8px; }")
    html = f'<html><head><meta charset="utf-8"><style>{style}</style></head><body>{body}</body></html>'
    html_path = pdf_path.with_suffix(".html")
    html_path.write_text(html, encoding="utf-8")
    subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                   check=True, capture_output=True)
    html_path.unlink()
    return pdf_path.exists()


def make_zip(zip_path, files):
    # files: Liste von Pfaden. Im Zip behalten sie ihren Pfad relativ zum Projektordner,
    # so landen sie nach dem Entpacken im Projektordner wieder am richtigen Ort.
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in files:
            # Dateien aus abgabe/ (die README.pdf) kommen ohne Unterordner ins Zip
            name = file.name if file.parent == OUT else file.relative_to(ROOT)
            zf.write(file, name)
    size_mb = zip_path.stat().st_size / 1024 ** 2
    print(f"  {zip_path.name}: {len(files)} Dateien, {size_mb:.1f} MB")
    if zip_path.stat().st_size > MAX_BYTES:
        print("  ACHTUNG: Datei ist grösser als 1 GB, Moodle lehnt sie ab.")


def main():
    OUT.mkdir(exist_ok=True)
    # Alte Zips löschen, damit nichts Veraltetes im Ordner bleibt
    for old in OUT.glob("*.zip"):
        old.unlink()

    problems = []

    print("Notebooks:")
    for name in NOTEBOOKS:
        path = ROOT / "notebooks" / f"{name}.ipynb"
        if not path.exists():
            problems.append(f"{path.name} fehlt")
            continue
        if not has_outputs(path):
            problems.append(f"{path.name} hat keine Outputs. Bitte in VS Code 'Run All' ausführen und speichern.")
        make_zip(OUT / f"{PREFIX}_{name}.zip", [path])

    print("Daten:")
    data_files = []

    # Kontrolldaten (Excel). Enthalten Geburtsdaten, gehören nur in die Abgabe, nie ins Repo.
    excel_folder = ROOT / "data" / "raw" / "schwarzfahrerdaten"
    excel_files = sorted(p for p in excel_folder.rglob("*") if p.is_file())
    if not excel_files:
        problems.append("Keine Excel-Dateien in data/raw/schwarzfahrerdaten gefunden")
    data_files += excel_files

    # Haltestellen, Kennzahlen aus Notebook 2 und Anleitung
    extra = [ROOT / "data" / "raw" / "haltestelle_haltekante.csv", ROOT / "requirements.txt"]
    extra += sorted((ROOT / "data" / "processed").glob("faelle_*.csv"))
    for path in extra:
        if path.exists():
            data_files.append(path)
        else:
            problems.append(f"{path.relative_to(ROOT)} fehlt")

    # README als PDF. Die PDF-Datei liegt nur kurz im Ordner abgabe/ und wird nach dem Zippen gelöscht.
    readme_pdf = OUT / "README.pdf"
    if readme_to_pdf(readme_pdf):
        data_files.append(readme_pdf)
    else:
        problems.append("README.pdf konnte nicht erstellt werden (Chrome oder Edge nicht gefunden)")

    make_zip(OUT / f"{PREFIX}_daten.zip", data_files)
    if readme_pdf.exists():
        readme_pdf.unlink()

    print()
    if problems:
        print("Bitte prüfen:")
        for problem in problems:
            print("  -", problem)
    else:
        print("Alles bereit im Ordner:", OUT)


if __name__ == "__main__":
    main()
