#!/usr/bin/env bash
# SPF: Grenze von 10 DNS-Abfragen. Eine kurze Kette und eine zu lange Kette von include-Einträgen; Abhilfe durch direkte IP-Angaben
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
step "1. Einträge anlegen: kurz.example.com (3 Abfragen), kette1 bis kette11 (verschachtelt), flach.example.com (direkte IP-Angaben)"
dns_add 'txt-record=dienst-a.example.com,"v=spf1 ip4:192.0.2.0/29 -all"'
dns_add 'txt-record=dienst-b.example.com,"v=spf1 ip4:192.0.2.8/29 -all"'
dns_add 'txt-record=kurz.example.com,"v=spf1 include:dienst-a.example.com include:dienst-b.example.com mx ~all"'
for i in $(seq 1 11); do dns_add "txt-record=kette$i.example.com,\"v=spf1 ip4:203.0.113.$i include:kette$((i+1)).example.com ~all\""; done
dns_add 'txt-record=kette12.example.com,"v=spf1 ip4:192.0.2.1 -all"'
dns_add 'txt-record=flach.example.com,"v=spf1 ip4:192.0.2.0/28 ip4:203.0.113.0/28 mx -all"'
dig +short +norecurse @127.0.0.1 -p 5353 TXT kette1.example.com
step "2. Abfragen zählen und mit pyspf vergleichen"
python3 $H/spf_lookups.py kurz.example.com kette1.example.com flach.example.com
step "3. Wo die Grenze überschritten wird: Ergebnis je Kettenlänge (IP 192.0.2.1 steht erst im letzten Glied)"
python3 - <<PY
import sys, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0, "$H/.."); import dnsconf, spf
for start in (12, 6, 3, 2, 1):
    erg, text = spf.check2(i='192.0.2.1', s='anna@kette%d.example.com' % start, h='x.example.net')
    print('Start bei kette%-2d (%2d include-Schritte): %s' % (start, 12 - start, erg))
PY
lab_down
