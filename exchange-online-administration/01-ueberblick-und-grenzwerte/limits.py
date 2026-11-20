#!/usr/bin/env python3
"""Exchange-Online-Grenzwerte als Tabelle und Rechenhilfe. Quelle der Werte: Microsoft Learn („Exchange Online-Grenzwerte“), gelesen am 20.11.2026;
Werte können sich ändern. Vor der Verwendung im Betrieb aktuelle Dokumentation prüfen."""
POSTFACH_GB = {'Exchange Online Plan 1 / Microsoft 365 E1': 50, 'Exchange Online Plan 2 / E3 / E5 / Business': 100, 'F3 / Kiosk': 2}
STANDARD_MB = 35        # Standard-Höchstgröße einer Nachricht laut Dokumentation (Abruf 20.11.2026)
MAX_MB = 150            # einstellbares Maximum
EMPF_MAX = 1000         # Obergrenze einstellbarer Empfängerzahl je Nachricht
ENC = 4 / 3             # Base64-Zuschlag bei Anhängen

print('Postfachgrößen (Stand 20.11.2026):')
for k, v in POSTFACH_GB.items(): print('  %-48s %4d GB' % (k, v))
print('\nNachrichtengröße (Standard %d MB, einstellbar bis %d MB):' % (STANDARD_MB, MAX_MB))
print('  %-24s %-14s %s' % ('Anhang (Datei)', 'nach Base64', 'passt in 35 MB?'))
for mb in (10, 20, 25, 26, 30, 100):
    kodiert = mb * ENC
    print('  %-24s %-14s %s' % ('%d MB' % mb, '%.1f MB' % kodiert, 'ja' if kodiert <= STANDARD_MB else 'nein'))
print('\nGrößte Datei, die bei Standardgrenze noch passt (ohne Text und Kopfzeilen): %.1f MB' % (STANDARD_MB / ENC))
print('Empfängerlimit je Nachricht: einstellbar bis %d' % EMPF_MAX)
