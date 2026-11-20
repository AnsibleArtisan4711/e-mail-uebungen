#!/usr/bin/env python3
"""Aufbewahrung: Wirkung einer Richtlinie auf Beispielnachrichten berechnen (Modell mit festem Stichtag 20.11.2026).
Regeln (erfunden): nach 90 Tagen ins Archiv verschieben, nach 365 Tagen löschen; Gerichtsverfahrenssperre (Litigation Hold) verhindert das Löschen."""
import datetime as dt
HEUTE = dt.date(2026, 11, 20); ARCHIV_TAGE, LOESCH_TAGE = 90, 365
MAILS = [('Rechnung 2026-11', dt.date(2026, 11, 2), False), ('Angebot Frühjahr', dt.date(2026, 4, 1), False), ('Vertrag 2025', dt.date(2025, 9, 15), False),
         ('Vertrag 2025 (Hold)', dt.date(2025, 9, 15), True), ('Newsletter alt', dt.date(2025, 1, 10), False)]
print('Stichtag %s; Archiv ab %d Tagen, Löschen ab %d Tagen' % (HEUTE, ARCHIV_TAGE, LOESCH_TAGE))
print('%-22s %-11s %-6s %-8s %s' % ('Nachricht', 'Datum', 'Alter', 'Hold', 'Wirkung'))
for n, d, hold in MAILS:
    alter = (HEUTE - d).days
    w = 'bleibt im Postfach' if alter < ARCHIV_TAGE else ('ins Archiv verschieben' if alter < LOESCH_TAGE else 'löschen')
    if hold and w == 'löschen': w = 'bleibt (Hold verhindert Löschen)'
    print('%-22s %-11s %-6d %-8s %s' % (n, d, alter, 'ja' if hold else 'nein', w))
