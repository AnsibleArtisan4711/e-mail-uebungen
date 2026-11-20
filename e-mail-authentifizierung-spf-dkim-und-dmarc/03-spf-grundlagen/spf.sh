#!/usr/bin/env bash
# SPF: Einträge anlegen, Ergebnisse (pass, fail, softfail, neutral, none, permerror) mit pyspf prüfen
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
step "1. SPF-Einträge im Test-DNS"
dns_add 'txt-record=example.com,"v=spf1 ip4:192.0.2.0/28 mx -all"'
dns_add 'txt-record=soft.example.com,"v=spf1 ip4:192.0.2.1 ~all"'
dns_add 'txt-record=neutral.example.com,"v=spf1 ip4:192.0.2.1 ?all"'
dns_add 'txt-record=doppelt.example.com,"v=spf1 ip4:192.0.2.1 -all"'
dns_add 'txt-record=doppelt.example.com,"v=spf1 -all"'
dns_add 'txt-record=tippfehler.example.com,"v=spf1 ip4:192.0.2.999 -all"'
for d in example.com soft.example.com neutral.example.com doppelt.example.com tippfehler.example.com; do echo "$d: $(dig +short +norecurse @127.0.0.1 -p 5353 TXT $d | tr '\n' ' ')"; done
step "2. Prüfergebnisse (spf_pruefen.py)"
python3 $H/spf_pruefen.py
lab_down
