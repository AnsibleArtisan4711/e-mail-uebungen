#!/usr/bin/env bash
# DNS für E-Mail: MX, A und TXT mit dig abfragen, MX-Auswahl in Python nachbilden
. "$(dirname "$0")/../lab.sh"
lab_up
D="dig +noall +answer +norecurse @127.0.0.1 -p 5353"
step "1. MX-Eintrag von example.com (Priorität und Mailserver)"
cmd $D MX example.com
step "2. A-Eintrag des Mailservers"
cmd $D A mail.example.com
step "3. TXT-Eintrag (SPF-Beispiel, siehe Kurs „E-Mail-Authentifizierung“)"
cmd $D TXT example.com
step "4. Domain ohne MX-Eintrag"
cmd dig +noall +comments +norecurse @127.0.0.1 -p 5353 MX kein-mx.example.com | grep -E 'status'
step "5. MX-Auswahl in Python (mx_auswahl.py)"
python3 "$(dirname "$0")/mx_auswahl.py" example.com kein-mx.example.com
step "6. Zweiter MX mit schlechterer Priorität hinzufügen"
echo 'mx-host=example.com,backup.example.com,20' >> $W/dnsmasq.conf; echo 'host-record=backup.example.com,127.0.0.3' >> $W/dnsmasq.conf
kill -HUP "$(cat $W/dnsmasq.pid)"; kill "$(cat $W/dnsmasq.pid)"; sleep 1; dnsmasq -C $W/dnsmasq.conf >/dev/null 2>&1; sleep 1
python3 "$(dirname "$0")/mx_auswahl.py" example.com
lab_down
