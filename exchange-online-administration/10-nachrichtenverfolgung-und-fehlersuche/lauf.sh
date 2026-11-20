#!/usr/bin/env bash
# Wertet einen erfundenen Message-Trace-Export aus (Python 3)
cd "$(dirname "$0")" || exit 1
python3 nachrichtenverfolgung.py beispiel_trace.csv
