#!/usr/bin/env bash
# Führt das Modell migration_planer.py aus (Python 3, erfundene Daten)
cd "$(dirname "$0")" || exit 1
python3 migration_planer.py
