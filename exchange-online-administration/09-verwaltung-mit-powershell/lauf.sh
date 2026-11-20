#!/usr/bin/env bash
# Prüft zwei Beispielskripte als Text (PowerShell wird nicht ausgeführt)
cd "$(dirname "$0")" || exit 1
python3 cmdlet_check.py beispiel_gut.ps1 beispiel_riskant.ps1
