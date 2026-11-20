#!/usr/bin/env python3
"""Transportregeln als kleines Regelwerk nachbilden (Modell, nicht der echte Regelmotor von Exchange Online).
Regeln werden nach Priorität (kleinere Zahl zuerst) ausgewertet; „stop“ beendet die weitere Verarbeitung. Alle Daten sind erfunden."""
REGELN = [
  dict(prio=0, name='Große Anhänge intern erlauben', wenn=lambda m: m['gross_mb'] > 20 and m['intern'], aktion=('weiter', 'keine Änderung'), stop=True),
  dict(prio=1, name='Ausführbare Anhänge blockieren', wenn=lambda m: any(a.endswith(('.exe', '.js', '.vbs')) for a in m['anhaenge']), aktion=('ablehnen', '5.7.1 Anhangtyp nicht erlaubt'), stop=True),
  dict(prio=2, name='Haftungsausschluss extern', wenn=lambda m: not m['intern'] and m['richtung'] == 'aus', aktion=('anhaengen', 'Disclaimer'), stop=False),
  dict(prio=3, name='Vertrauliche Betreffs markieren', wenn=lambda m: 'vertraulich' in m['betreff'].lower() and not m['intern'], aktion=('betreff', '[EXTERN-VERTRAULICH]'), stop=False),
  dict(prio=4, name='Kopie an Archiv bei Rechnung', wenn=lambda m: 'rechnung' in m['betreff'].lower(), aktion=('bcc', 'archiv@example.com'), stop=False),
]
NACHRICHTEN = [
  dict(nr=1, betreff='Rechnung 2026-11', intern=False, richtung='aus', gross_mb=1, anhaenge=['rechnung.pdf']),
  dict(nr=2, betreff='Vertraulich: Angebot', intern=False, richtung='aus', gross_mb=2, anhaenge=[]),
  dict(nr=3, betreff='Tool', intern=False, richtung='ein', gross_mb=3, anhaenge=['setup.exe']),
  dict(nr=4, betreff='Videoentwurf', intern=True, richtung='intern', gross_mb=25, anhaenge=['video.mp4']),
  dict(nr=5, betreff='Rechnung vertraulich', intern=False, richtung='aus', gross_mb=1, anhaenge=['r.pdf']),
]
for m in NACHRICHTEN:
    print('Nachricht %d: "%s" (%s, %d MB, Anhänge: %s)' % (m['nr'], m['betreff'], m['richtung'], m['gross_mb'], ', '.join(m['anhaenge']) or '-'))
    ende = False; treffer = 0
    for r in sorted(REGELN, key=lambda r: r['prio']):
        if ende: break
        if r['wenn'](m):
            treffer += 1; print('   Regel %d „%s“ -> %s: %s%s' % (r['prio'], r['name'], r['aktion'][0], r['aktion'][1], ' (weitere Regeln übersprungen)' if r['stop'] else ''))
            ende = r['stop']
    if not treffer: print('   keine Regel getroffen -> unverändert zugestellt')
