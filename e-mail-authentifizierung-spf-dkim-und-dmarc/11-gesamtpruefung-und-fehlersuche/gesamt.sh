#!/usr/bin/env bash
# Gesamtprüfung: SPF, DKIM und DMARC im Zusammenspiel mit dem privaten Postfix (echte Zustellung, echte Prüfung der Maildir-Dateien)
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
step "1. DNS: SPF für example.com und example.org, DKIM-Schlüssel sel1, DMARC mit p=reject"
mkdir -p $W/keys && opendkim-genkey -b 2048 -d example.com -s sel1 -D $W/keys
WERT=$(grep -o '"[^"]*"' $W/keys/sel1.txt | tr -d '"\n')
dns_add 'txt-record=example.com,"v=spf1 ip4:127.0.0.0/8 -all"'
dns_add 'txt-record=example.org,"v=spf1 ip4:127.0.0.0/8 -all"'
dns_add "$(python3 -c "
import sys; t=sys.argv[1]; print('txt-record=sel1._domainkey.example.com,' + ','.join('\"%s\"' % t[i:i+255] for i in range(0, len(t), 255)))" "$WERT")"
dns_add 'txt-record=_dmarc.example.com,"v=DMARC1; p=reject; rua=mailto:dmarc-berichte@example.com"'
step "2. Drei Nachrichten senden (echt, gefälscht, über Mailingliste verändert)"
python3 $H/senden.py $W/keys sel1; sleep 3
step "3. Prüfung der zugestellten Nachrichten (gesamtpruefung.py)"
python3 $H/gesamtpruefung.py /home/t38alice/Maildir/new
lab_down
