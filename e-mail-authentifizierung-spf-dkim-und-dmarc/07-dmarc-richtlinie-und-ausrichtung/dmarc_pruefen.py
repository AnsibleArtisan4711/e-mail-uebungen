#!/usr/bin/env python3
"""DMARC: Eintrag suchen und Ausrichtung (Alignment) bewerten. Die Eingaben (SPF- und DKIM-Ergebnisse) sind vorgegebene Beispielfälle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import mailauth

# (From-Domain, SPF-Ergebnis, SPF-Domain (MAIL FROM/HELO), DKIM-Ergebnis, DKIM-Domain (d=), Beschreibung)
FAELLE = [
  ('example.com',       'pass', 'example.com',            'none', '',                       'SPF besteht, gleiche Domain'),
  ('example.com',       'pass', 'bounce.example.com',     'none', '',                       'SPF besteht, Subdomain (relaxed)'),
  ('example.com',       'pass', 'versand.example.net',    'none', '',                       'SPF besteht, aber andere Domain'),
  ('example.com',       'fail', 'example.com',            'pass', 'example.com',            'DKIM ausgerichtet, SPF scheitert'),
  ('example.com',       'pass', 'versand.example.net',    'pass', 'newsletter.example.net', 'Dienstleister, beides andere Domain'),
  ('info.example.com',  'fail', '',                       'fail', '',                       'Subdomain ohne eigenen Eintrag'),
  ('strikt.example.com','pass', 'mail.strikt.example.com','none', '',                       'strikt: Subdomain im Absender'),
  ('strikt.example.com','pass', 'strikt.example.com',     'none', '',                       'strikt: gleiche Domain'),
  ('example.org',       'pass', 'example.org',            'pass', 'example.org',            'Domain ohne DMARC-Eintrag'),
]
MASSNAHME = {'none': 'nur melden', 'quarantine': 'in Quarantäne/Spam', 'reject': 'abweisen'}
print('%-19s %-7s %-12s %-11s %s' % ('From-Domain', 'DMARC', 'Richtlinie', 'bei fail', 'Fall / Begründung'))
for hf, sr, sd, dr, dd, text in FAELLE:
    erg, pol, grund = mailauth.dmarc_auswerten(hf, sr, sd, dr, dd)
    aktion = MASSNAHME.get(pol, '-') if erg == 'fail' else '-'
    print('%-19s %-7s %-12s %-11s %s (%s)' % (hf, erg, pol, aktion, text, grund))
