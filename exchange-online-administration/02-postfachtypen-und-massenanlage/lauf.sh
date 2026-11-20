#!/usr/bin/env bash
# Prüft die CSV-Datei für die Massenanlage (Python 3, erfundene Daten)
cd "$(dirname "$0")" || exit 1
python3 postfach_csv.py postfaecher.csv
