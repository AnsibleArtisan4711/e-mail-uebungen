#!/usr/bin/env python3
"""Nachrichtenverfolgung auswerten (erfundene Beispieldaten im Stil eines Message-Trace-Exports): Status zählen, Fehler deuten, Verlauf einer Nachricht.
Die Deutung der Statuscodes stammt aus Fachwissen und ist nicht bestätigt."""
import csv, collections, sys
DEUTUNG = {'5.1.1': 'Empfänger existiert nicht (Tippfehler oder Konto gelöscht)', '5.7.1': 'Nachricht nicht zugelassen (z. B. Absender nicht berechtigt, Richtlinie)',
           '4.4.0': 'Zielserver nicht erreichbar (zeitweilig; erneuter Versuch)', '4.4.7': 'Zustellung nach Ablauf der Wiederholungszeit aufgegeben'}
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter=';'))
z = collections.Counter(r['Status'] for r in rows)
print('Nachrichten: %d' % len(rows)); [print('  %-15s %d' % (k, v)) for k, v in z.most_common()]
print('\nNicht zugestellt (Failed/Pending) mit Deutung:')
for r in rows:
    if r['Status'] in ('Failed', 'Pending'):
        code = next((c for c in DEUTUNG if c in r['Detail']), None)
        print('  %s  %-10s %-34s -> %s' % (r['Zeit'], r['Status'], r['Empfaenger'], DEUTUNG.get(code, 'unbekannt')))
print('\nVerlauf zu partner@partner-b.example.net:')
for r in rows:
    if r['Empfaenger'] == 'partner@partner-b.example.net': print('  %s  %-8s %s' % (r['Zeit'], r['Status'], r['Detail'][:60]))
print('\nSchutz (gefiltert oder in Quarantäne):', ', '.join('%s (%s)' % (r['Absender'], r['Status']) for r in rows if r['Status'] in ('FilteredAsSpam', 'Quarantined')))
