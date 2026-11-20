#!/usr/bin/env python3
"""Postfix-Protokoll auswerten: Zustellstatus zählen, Ablehnungen nach Grund, häufigste Empfänger.
Aufruf: python3 log_auswerten.py maillog   (Beispieldatei: beispiel_maillog.txt)"""
import re, sys, collections

status = collections.Counter(); gruende = collections.Counter(); empf = collections.Counter(); fehler = collections.Counter()
for z in open(sys.argv[1] if len(sys.argv) > 1 else 'beispiel_maillog.txt', encoding='utf-8'):
    m = re.search(r'to=<([^>]*)>.*status=(\w+) \((.*)\)', z)
    if m:
        adr, st, rest = m.groups(); status[st] += 1; empf[adr] += 1
        if st != 'sent': fehler[re.sub(r'\[[0-9.]+\]', '[IP]', rest)[:60]] += 1
    elif 'status=sent' in z:
        status['sent'] += 1
    m = re.search(r'NOQUEUE: reject: (\w+) from .*?: (\d{3}) ([\d.]+) (.*?); from=', z)
    if m:
        gruende['%s %s %s' % (m.group(2), m.group(3), re.sub(r'<[^>]*>: ', '', m.group(4))[:60])] += 1
print('Zustellstatus:');   [print('  %-9s %d' % (k, v)) for k, v in status.most_common()]
print('Fehlerursachen (nicht sent):'); [print('  %dx  %s' % (v, k)) for k, v in fehler.most_common()]
print('Ablehnungen beim SMTP-Dialog (NOQUEUE):'); [print('  %dx  %s' % (v, k)) for k, v in gruende.most_common()]
print('Empfänger:');       [print('  %dx  %s' % (v, k)) for k, v in empf.most_common(3)]
