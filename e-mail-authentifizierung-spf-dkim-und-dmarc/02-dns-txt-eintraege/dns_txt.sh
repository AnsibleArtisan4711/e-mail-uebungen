#!/usr/bin/env bash
# TXT-Einträge für E-Mail: kurzer SPF-Eintrag, langer DKIM-Schlüssel (geteilt in Abschnitte), Abfrage mit dig und Python
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
D="dig +noall +answer +norecurse @127.0.0.1 -p 5353"
step "1. Kurzer Eintrag (SPF) in einem Abschnitt"
dns_add 'txt-record=example.com,"v=spf1 mx -all"'
cmd $D TXT example.com
step "2. Langer Eintrag: öffentlicher RSA-Schlüssel (2048 Bit) als DKIM-Wert"
openssl genrsa -out $W/k.pem 2048 2>/dev/null
P=$(openssl rsa -in $W/k.pem -pubout -outform der 2>/dev/null | base64 -w0)
TXT="v=DKIM1; k=rsa; p=$P"
echo "Gesamtlänge des Werts: ${#TXT} Zeichen"
python3 $H/txt_split.py demo._domainkey.example.com "$TXT" > $W/zeile.txt 2>/dev/null
dns_add "$(cat $W/zeile.txt)"
step "3. Teillängen (jeder Abschnitt höchstens 255 Zeichen)"
python3 $H/txt_split.py x "$TXT" 2>&1 >/dev/null
step "4. dig zeigt die Abschnitte getrennt, Python setzt sie zusammen"
$D TXT demo._domainkey.example.com | sed -E 's/"p=[A-Za-z0-9+\/]{20}[A-Za-z0-9+\/=]*"/"p=<…>"/; s/"([^"]{20})[^"]*"/"\1…"/g'
python3 - <<PY
import sys; sys.path.insert(0, "$H/.."); import dnsconf
t = dnsconf.txt('demo._domainkey.example.com')[0]
print('zusammengesetzt: %d Zeichen, beginnt mit %r' % (len(t), t[:24]))
print('identisch mit dem Original:', t == "$TXT")
PY
step "5. Typische Fehler im Wert: fehlendes Semikolon, Leerzeichen im Schlüssel"
python3 - <<PY
import re
for beschr, w in [('richtig', 'v=DKIM1; k=rsa; p=ABC'), ('Semikolon fehlt', 'v=DKIM1 k=rsa; p=ABC'), ('Leerzeichen im Schlüssel', 'v=DKIM1; k=rsa; p=AB C')]:
    felder = dict(f.strip().split('=', 1) for f in w.split(';') if '=' in f)
    ok = felder.get('v') == 'DKIM1' and re.fullmatch(r'[A-Za-z0-9+/=]+', felder.get('p', '')) is not None
    print('%-26s -> %s' % (beschr, 'gültig' if ok else 'ungültig'), felder if not ok else '')
PY
lab_down
