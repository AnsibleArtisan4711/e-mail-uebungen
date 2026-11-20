#!/usr/bin/env bash
# DMARC: Einträge anlegen und die Auswertung von Alignment und Richtlinie an Beispielfällen durchspielen
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
step "1. DMARC-Einträge im Test-DNS"
dns_add 'txt-record=_dmarc.example.com,"v=DMARC1; p=quarantine; sp=reject; pct=100; rua=mailto:dmarc-berichte@example.com; adkim=r; aspf=r"'
dns_add 'txt-record=_dmarc.strikt.example.com,"v=DMARC1; p=reject; adkim=s; aspf=s"'
for d in example.com strikt.example.com info.example.com; do echo "_dmarc.$d: $(dig +short +norecurse @127.0.0.1 -p 5353 TXT _dmarc.$d | tr '\n' ' ')"; done
step "2. Auswertung (dmarc_pruefen.py)"
python3 $H/dmarc_pruefen.py
lab_down
