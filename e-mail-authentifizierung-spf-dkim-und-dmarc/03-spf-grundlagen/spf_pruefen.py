#!/usr/bin/env python3
"""SPF-Prüfung mit pyspf gegen den Test-DNS-Server. Jede Zeile: Absender-IP, Absenderadresse (MAIL FROM), HELO-Name, Erwartung."""
import sys, os, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dnsconf, spf

FAELLE = [
  ('192.0.2.5',   'anna@example.com',        'mail.example.com', 'ip4-Bereich der Domain'),
  ('127.0.0.1',   'anna@example.com',        'mail.example.com', 'über den MX (mail.example.com = 127.0.0.1)'),
  ('198.51.100.7','anna@example.com',        'fremd.example.net', 'fremde Adresse, Domain mit -all'),
  ('198.51.100.7','anna@soft.example.com',   'fremd.example.net', 'fremde Adresse, Domain mit ~all'),
  ('198.51.100.7','anna@neutral.example.com','fremd.example.net', 'fremde Adresse, Domain mit ?all'),
  ('198.51.100.7','anna@kein-mx.example.com','fremd.example.net', 'Domain ohne SPF-Eintrag'),
  ('192.0.2.1',   'anna@doppelt.example.com','x.example.net',    'zwei SPF-Einträge'),
  ('192.0.2.1',   'anna@tippfehler.example.com','x.example.net', 'ungültige Adresse im Eintrag'),
]
print('%-14s %-30s %-10s %s' % ('IP', 'MAIL FROM', 'Ergebnis', 'Fall'))
for ip, absender, helo, fall in FAELLE:
    erg, text = spf.check2(i=ip, s=absender, h=helo)
    print('%-14s %-30s %-10s %s' % (ip, absender, erg, fall))
