#!/usr/bin/env bash
# DKIM-Betrieb: Selektoren, Schlüsselwechsel mit Überlappung, Folgen beim zu frühen Löschen des alten Schlüssels
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
pub() { local W2; W2=$(grep -o '"[^"]*"' $W/keys/$1.txt | tr -d '"\n'); dns_add "$(python3 -c "
import sys; t=sys.argv[2]; print('txt-record=%s._domainkey.example.com,' % sys.argv[1] + ','.join('\"%s\"' % t[i:i+255] for i in range(0, len(t), 255)))" $1 "$W2")"; }
mkdir -p $W/keys
step "1. Zwei Selektoren erzeugen: sel2026a (aktuell) und sel2026b (nächster)"
opendkim-genkey -b 2048 -d example.com -s sel2026a -D $W/keys; opendkim-genkey -b 2048 -d example.com -s sel2026b -D $W/keys
pub sel2026a
cat > $W/pr.py <<PY
import sys, os; sys.path.insert(0, "$H/.."); import dnsconf, dkim
def get_txt(n, timeout=5):
    t = dnsconf.txt(n.decode()); return t[0].encode() if t else None
MSG = b'From: Anna <anna@example.com>\r\nTo: Bob <bob@example.net>\r\nSubject: Nachricht %s\r\nDate: Fri, 20 Nov 2026 06:00:00 +0100\r\nMessage-ID: <%s@example.com>\r\n\r\nText.\r\n'
def sign(sel, tag):
    m = MSG % (tag.encode(), tag.encode()); return dkim.sign(m, sel.encode(), b'example.com', open("$W/keys/%s.private" % sel, 'rb').read()) + m
def check(label, m): print('%-52s %s' % (label, 'pass' if dkim.verify(m, dnsfunc=get_txt) else 'fail'))
if sys.argv[1] == 'sign':
    open(sys.argv[3], 'wb').write(sign(sys.argv[2], sys.argv[4]))
else:
    check(sys.argv[2], open(sys.argv[3], 'rb').read())
PY
python3 $W/pr.py sign sel2026a $W/alt.eml alt
step "2. Signaturen der alten Nachricht lesen (dkim_tags.py)"
python3 $H/dkim_tags.py $W/alt.eml
step "3. Neuen Schlüssel veröffentlichen; ab jetzt wird mit sel2026b signiert (Überlappung: beide Schlüssel im DNS)"
pub sel2026b
python3 $W/pr.py sign sel2026b $W/neu.eml neu
python3 $W/pr.py check "alte Nachricht (sel2026a), beide Schlüssel im DNS" $W/alt.eml
python3 $W/pr.py check "neue Nachricht (sel2026b), beide Schlüssel im DNS" $W/neu.eml
step "4. Alten Schlüssel zu früh aus dem DNS entfernen"
dns_del 'sel2026a._domainkey'
python3 $W/pr.py check "alte Nachricht (sel2026a), alter Schlüssel entfernt" $W/alt.eml
python3 $W/pr.py check "neue Nachricht (sel2026b), alter Schlüssel entfernt" $W/neu.eml
lab_down
