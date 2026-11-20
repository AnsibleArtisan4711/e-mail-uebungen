#!/usr/bin/env python3
"""Verteilerlisten auflösen: verschachtelte Gruppen, Schleifen, Mehrfachnennungen und die Empfängergrenze je Nachricht.
Die Gruppen sind erfunden. Das Verhalten echter Verteilerlisten (z. B. Erweiterung auf dem Server) ist Fachwissen und nicht bestätigt."""
GRUPPEN = {
  'alle@example.com':       ['vertrieb@example.com', 'technik@example.com', 'anna@example.com'],
  'vertrieb@example.com':   ['bernd@example.com', 'carla@example.com', 'anna@example.com'],
  'technik@example.com':    ['dora@example.com', 'erik@example.com', 'alle-extern@example.com'],
  'alle-extern@example.com':['technik@example.com', 'gast@example.net'],      # Schleife: technik -> alle-extern -> technik
}
def aufloesen(name, besucht=None, pfad=()):
    besucht = besucht if besucht is not None else set(); ergebnis = []; schleifen = []
    if name in pfad: return [], ['Schleife: ' + ' -> '.join(pfad + (name,))]
    for m in GRUPPEN.get(name, []):
        if m in GRUPPEN:
            e, s = aufloesen(m, besucht, pfad + (name,)); ergebnis += e; schleifen += s
        else: ergebnis.append(m)
    return ergebnis, schleifen

for g in ('vertrieb@example.com', 'alle@example.com'):
    e, s = aufloesen(g)
    eindeutig = sorted(set(e))
    print('%s: %d Nennungen, %d verschiedene Empfänger' % (g, len(e), len(eindeutig)))
    for x in eindeutig: print('   ', x)
    for x in s: print('    Hinweis:', x)
LIMIT = 1000
print('\nEmpfängerlimit je Nachricht (einstellbar, höchstens %d): ein Verteiler mit 1200 Mitgliedern würde ohne Aufteilung abgewiesen.' % LIMIT)
