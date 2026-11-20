#!/usr/bin/env python3
"""Prüft eine CSV-Datei für die Massenanlage von Postfächern, bevor sie an ein PowerShell-Skript übergeben wird (Duplikate, Adressen, Typen, Domains).
Aufruf: python3 postfach_csv.py postfaecher.csv"""
import csv, re, sys, collections
DOMAINS = {'example.com', 'example.net'}        # im Test-Tenant akzeptierte Domains (erfunden)
TYPEN = {'user', 'shared', 'room', 'equipment'}
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter=';'))
zaehl = collections.Counter(r['smtp'].lower() for r in rows)
probleme = 0
print('%-4s %-26s %-10s %s' % ('Zeile', 'Adresse', 'Typ', 'Ergebnis'))
for i, r in enumerate(rows, 2):
    fehler = []
    m = re.fullmatch(r'[A-Za-z0-9._-]+@([A-Za-z0-9.-]+)', r['smtp'])
    if not m: fehler.append('ungültige Adresse')
    elif m.group(1).lower() not in DOMAINS: fehler.append('Domain nicht akzeptiert')
    if zaehl[r['smtp'].lower()] > 1: fehler.append('doppelt')
    if r['typ'] not in TYPEN: fehler.append('unbekannter Typ')
    if r['typ'] == 'user' and not r['lizenz']: fehler.append('Lizenz fehlt')
    if r['typ'] != 'user' and r['lizenz']: fehler.append('Lizenz nicht nötig (Shared/Raum/Gerät ohne Lizenz, solange keine Sonderfunktionen; Fachwissen)')
    probleme += bool(fehler)
    print('%-4d %-26s %-10s %s' % (i, r['smtp'], r['typ'], 'ok' if not fehler else '; '.join(fehler)))
print('\n%d Zeilen, %d mit Problemen' % (len(rows), probleme))
