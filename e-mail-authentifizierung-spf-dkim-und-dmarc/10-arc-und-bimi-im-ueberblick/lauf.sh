#!/usr/bin/env bash
# Prüft den Aufbau einer ARC-Kette und BIMI-Einträge (Python 3, erfundene Beispieldaten)
cd "$(dirname "$0")" || exit 1
python3 arc_header.py beispiel_arc.txt
