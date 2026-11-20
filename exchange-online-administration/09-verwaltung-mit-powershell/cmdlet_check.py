#!/usr/bin/env python3
"""Statische Prüfung von PowerShell-Skripten (Textprüfung, das Skript wird NICHT ausgeführt): riskante Muster vor dem Einsatz erkennen.
Die Liste bekannter Verben ist eine Auswahl aus dem Gedächtnis (Get, Set, New, Remove, Connect, Disconnect, Import, Select, Export); nicht gegen die Dokumentation geprüft.
Aufruf: python3 cmdlet_check.py skript.ps1 ..."""
import re, sys
SCHREIBEND = ('Set-', 'New-', 'Remove-', 'Enable-', 'Disable-', 'Add-')
VERBEN = ('Get', 'Set', 'New', 'Remove', 'Connect', 'Disconnect', 'Import', 'Select', 'Export', 'Enable', 'Disable', 'Add', 'Where', 'ForEach')
for pfad in sys.argv[1:]:
    print('Datei:', pfad); funde = []
    zeilen = open(pfad, encoding='utf-8').read().splitlines()
    for i, z in enumerate(zeilen, 1):
        s = z.split('#')[0]
        if re.search(r'\$\w*(passwort|password|kennwort)\w*\s*=\s*"', s, re.I): funde.append((i, 'Kennwort im Klartext im Skript'))
        if 'Get-Mailbox' in s and 'ResultSize Unlimited' in s and 'Filter' not in s and 'Identity' not in s: funde.append((i, 'alle Postfächer ohne Filter'))
        if any(c in s for c in SCHREIBEND) and '-WhatIf' not in s and '-Confirm' not in s and not s.strip().startswith('Connect'):
            if re.search(r'\b(Set|New|Remove|Enable|Disable|Add)-\w+', s): funde.append((i, 'ändernder Befehl ohne -WhatIf/-Confirm'))
        for c in re.findall(r'\b([A-Za-z]+)-[A-Za-z]+', s):
            if c not in VERBEN and c not in ('Do',): pass
        m = re.search(r'\bDo-\w+', s)
        if m: funde.append((i, 'Befehlsname unbekannt/nicht genehmigtes Verb: ' + m.group(0)))
        if 'RedirectMessageTo' in s: funde.append((i, 'Regel leitet Nachrichten um: Wirkung und Zielsystem prüfen'))
    if 'Connect-ExchangeOnline' not in '\n'.join(zeilen): funde.append((0, 'keine Verbindung (Connect-ExchangeOnline) im Skript'))
    if 'Disconnect-ExchangeOnline' not in '\n'.join(zeilen): funde.append((0, 'Verbindung wird nicht getrennt (Disconnect-ExchangeOnline)'))
    for i, t in funde: print('  Zeile %-3s %s' % (i or '-', t))
    print('  -> %d Hinweis(e)' % len(funde)); print()
