#!/usr/bin/env python3
"""ARC-Kopfzeilen: Aufbau prüfen (Satz je Station, lückenlose Nummerierung, Kettenstatus cv=). Prüft NICHT die Signaturen.
BIMI: Aufbau des DNS-Eintrags prüfen. Beispieldaten erfunden."""
import sys, re, email, email.policy

def tags(s):
    return {k.strip(): v.strip() for k, v in (p.split('=', 1) for p in re.sub(r'\s+', ' ', s).split(';') if '=' in p)}

msg = email.message_from_binary_file(open(sys.argv[1] if len(sys.argv) > 1 else 'beispiel_arc.txt', 'rb'), policy=email.policy.compat32)
saetze = {}
for name in ('ARC-Seal', 'ARC-Message-Signature', 'ARC-Authentication-Results'):
    for h in msg.get_all(name, []):
        i = int(tags(h.split(';', 1)[1] if name.endswith('Results') else h)['i']) if not name.endswith('Results') else int(tags(h.split(';', 1)[0])['i'])
        saetze.setdefault(i, {})[name] = h
print('Gefundene Stationen (i=):', sorted(saetze))
ok = True
for i in sorted(saetze):
    fehlt = [n for n in ('ARC-Seal', 'ARC-Message-Signature', 'ARC-Authentication-Results') if n not in saetze[i]]
    seal = tags(saetze[i].get('ARC-Seal', ''))
    erwartet = 'none' if i == 1 else 'pass'
    print('  i=%d  Satz %s  cv=%s (erwartet %s)  Siegel von d=%s' % (i, 'vollständig' if not fehlt else 'UNVOLLSTÄNDIG: ' + ', '.join(fehlt), seal.get('cv'), erwartet, seal.get('d')))
    ok &= not fehlt and seal.get('cv') == erwartet
nummern = sorted(saetze)
ok &= nummern == list(range(1, len(nummern) + 1))
print('Nummerierung lückenlos ab 1:', 'ja' if nummern == list(range(1, len(nummern) + 1)) else 'nein')
print('Aufbau der Kette insgesamt:', 'in Ordnung (Signaturen nicht geprüft)' if ok else 'fehlerhaft')
print()
print('BIMI-Eintrag (default._bimi.example.com):')
for bimi in ('v=BIMI1; l=https://example.com/logo.svg; a=', 'v=BIMI1; l=http://example.com/logo.svg;', 'v=BIMI2; l=https://example.com/logo.svg;'):
    t = tags(bimi)
    probleme = []
    if t.get('v') != 'BIMI1': probleme.append('v muss BIMI1 sein')
    if not t.get('l', '').startswith('https://'): probleme.append('l= muss eine https-Adresse sein')
    if not t.get('a'): probleme.append('a= (Zertifikat) leer – ohne Zertifikat zeigen viele Empfänger kein Logo (Fachwissen)')
    print('  %-62s %s' % (bimi, 'ok' if not probleme else '; '.join(probleme)))
