#!/usr/bin/env python3
"""Schrittweise DMARC-Einführung: Wirkung der Richtlinien auf die eigenen Absender abschätzen.
Die Absenderliste und Mengen sind erfunden; im Betrieb stammen sie aus den DMARC-Berichten (Modul 8)."""
# (Quelle, Mails pro Monat, SPF ausgerichtet, DKIM ausgerichtet, legitim)
QUELLEN = [
  ('eigener Mailserver',             5200, True,  True,  True),
  ('Newsletter-Dienst',              3100, False, False, True),
  ('Rechnungssystem (Cloud)',         800, False, True,  True),
  ('Scanner/Drucker (kann nicht signieren)', 120, True, False, True),
  ('Weiterleitungen/Mailinglisten',   150, False, False, True),
  ('Fälschungen (unbekannt)',         400, False, False, False),
]

def fail(q): return not (q[2] or q[3])

def bericht(titel, quellen):
    leg = [q for q in quellen if q[4]]; ges = sum(q[1] for q in quellen); lges = sum(q[1] for q in leg)
    lfail = sum(q[1] for q in leg if fail(q)); ffail = sum(q[1] for q in quellen if not q[4] and fail(q))
    print(titel)
    print('  legitime Mails mit DMARC-fail: %d von %d (%.1f %%)   Fälschungen mit fail: %d' % (lfail, lges, 100.0 * lfail / lges, ffail))
    for q in leg:
        if fail(q): print('    - zu beheben: %-42s %5d Mails/Monat' % (q[0], q[1]))
    return lfail

lf = bericht('Ausgangslage:', QUELLEN)
print()
print('Wirkung der Richtlinie auf legitime Mails (fail-Menge x pct):')
print('  %-34s %-18s %s' % ('Richtlinie', 'legitime verloren', 'Fälschungen abgewehrt'))
for p, pct in (('none', 100), ('quarantine', 10), ('quarantine', 50), ('quarantine', 100), ('reject', 100)):
    if p == 'none': print('  %-34s %-18s %s' % ('p=none (nur Berichte)', '0', '0')); continue
    print('  %-34s %-18d %d' % ('p=%s pct=%d' % (p, pct), round(lf * pct / 100), round(400 * pct / 100)))
print()
# Behebung: Dienstleister signiert mit eigener Domain, Rechnungssystem bekommt SPF-Ausrichtung per Subdomain, Scanner wird über den Mailserver geleitet
BEHOBEN = {'Newsletter-Dienst': (False, True), 'Rechnungssystem (Cloud)': (True, True), 'Scanner/Drucker (kann nicht signieren)': (True, True)}
neu = [(q[0], q[1]) + BEHOBEN.get(q[0], (q[2], q[3])) + (q[4],) for q in QUELLEN]
bericht('Nach der Behebung (angenommen: Newsletter-Dienst signiert mit d=Domain, Scanner über eigenen Server):', neu)
print('  übrig: Weiterleitungen/Mailinglisten (ändern Nachricht oder Absender; mit ARC oder Ausnahmen behandeln, Modul 10)')
