#!/usr/bin/env python3
"""DKIM-Signatur einer Nachricht lesen und bewerten (nur Aufbau, keine kryptografische Prüfung).
Aufruf: python3 dkim_tags.py <Nachrichtendatei>"""
import sys, re, email, email.policy

msg = email.message_from_binary_file(open(sys.argv[1], 'rb'), policy=email.policy.compat32)
von = re.search(r'@([\w.-]+)', msg['From']).group(1).lower()
for sig in msg.get_all('DKIM-Signature', []):
    t = {k.strip(): v.replace(' ', '').replace('\r\n', '').replace('\n', '').replace('\t', '') for k, v in (p.split('=', 1) for p in sig.split(';') if '=' in p)}
    print('Signatur d=%s s=%s a=%s c=%s' % (t.get('d'), t.get('s'), t.get('a'), t.get('c')))
    hdr = [h.lower() for h in t.get('h', '').split(':')]
    print('  signierte Kopfzeilen:', ', '.join(hdr))
    pruef = [
      ('From ist signiert (Pflicht)', 'from' in hdr),
      ('Algorithmus rsa-sha256 (nicht sha1)', t.get('a') == 'rsa-sha256'),
      ('d= passt zur From-Domain (Ausrichtung für DMARC)', t.get('d', '').lower() == von or von.endswith('.' + t.get('d', '').lower())),
      ('kein l= (Längenbegrenzung erlaubt Anhängen von Text)', 'l' not in t),
      ('Zeitstempel t= vorhanden', 't' in t),
    ]
    for text, ok in pruef: print('  [%s] %s' % ('ok' if ok else '!!', text))
