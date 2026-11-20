#!/usr/bin/env python3
"""SPF: DNS-Abfragen zählen. Nach der SPF-Regel dürfen bei der Auswertung höchstens 10 Mechanismen/Modifikatoren mit DNS-Abfrage
vorkommen (include, a, mx, ptr, exists, redirect). Dieses Skript zählt sie rekursiv (vereinfacht: ohne die Einzelabfragen innerhalb von `mx`)."""
import sys, os, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dnsconf, spf

ZAEHLT = ('include', 'a', 'mx', 'ptr', 'exists', 'redirect')

def zaehle(domain, tiefe=0, besucht=None):
    besucht = besucht or set()
    if domain in besucht: return 0
    besucht.add(domain)
    sp = [t for t in dnsconf.txt(domain) if t.lower().startswith('v=spf1')]
    if len(sp) != 1: return 0
    n = 0
    for term in sp[0].split()[1:]:
        t = term.lstrip('+-~?')
        name = t.split(':', 1)[0].split('=', 1)[0].split('/', 1)[0]
        if name in ZAEHLT:
            n += 1
            if name in ('include', 'redirect'):
                n += zaehle(t.split(':', 1)[-1].split('=', 1)[-1], tiefe + 1, besucht)
    return n

print('%-24s %-10s %-12s %s' % ('Domain', 'Zähler', 'Grenze', 'pyspf-Ergebnis (IP 192.0.2.1)'))
for d in sys.argv[1:]:
    n = zaehle(d)
    erg, text = spf.check2(i='192.0.2.1', s='anna@' + d, h='x.example.net')
    print('%-24s %-10d %-12s %s' % (d, n, 'ok' if n <= 10 else 'zu viele', erg + ('' if erg != 'permerror' else ' – ' + text[:42])))
