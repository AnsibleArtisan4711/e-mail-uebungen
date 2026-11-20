#!/usr/bin/env bash
# Grenzwerte und Base64-Zuschlag (Python 3)
cd "$(dirname "$0")" || exit 1
python3 limits.py
echo; echo "## Gegenprobe: Base64-Zuschlag mit echter Datei (10 MB Zufallsdaten)"
head -c 10485760 /dev/urandom > /tmp/p37.bin; echo "Original:   $(stat -c %s /tmp/p37.bin) Bytes"
echo "Base64 (76 Zeichen je Zeile): $(base64 /tmp/p37.bin | wc -c) Bytes"; rm -f /tmp/p37.bin
