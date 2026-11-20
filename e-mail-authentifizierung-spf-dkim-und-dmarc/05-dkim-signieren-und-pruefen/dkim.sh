#!/usr/bin/env bash
# DKIM: Schlüsselpaar mit opendkim-genkey erzeugen, öffentlichen Teil im DNS veröffentlichen, signieren und prüfen
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
step "1. Schlüsselpaar erzeugen (opendkim-genkey, 2048 Bit, Selektor sel1)"
mkdir -p $W/keys && opendkim-genkey -b 2048 -d example.com -s sel1 -D $W/keys
ls $W/keys | sed 's/^/Datei: /'
step "2. Öffentlichen Teil als TXT-Eintrag veröffentlichen (sel1._domainkey.example.com)"
WERT=$(grep -o '"[^"]*"' $W/keys/sel1.txt | tr -d '"\n')
echo "Eintragsbeginn: ${WERT:0:40}…  (Länge ${#WERT})"
dns_add "$(python3 -c "
import sys; t=sys.argv[1]; print('txt-record=sel1._domainkey.example.com,' + ','.join('\"%s\"' % t[i:i+255] for i in range(0, len(t), 255)))" "$WERT")"
dig +short +norecurse @127.0.0.1 -p 5353 TXT sel1._domainkey.example.com | grep -o '" "' | wc -l | awk '{print "Abschnitte im DNS: " $1+1}'
step "3. Signieren und prüfen (dkim_signieren.py)"
python3 $H/dkim_signieren.py $W/keys sel1
lab_down
