#!/usr/bin/env python3
"""Modell der Schutzentscheidung (KEINE echte Bewertung von Exchange Online Protection): Rangfolge von Schadsoftware, Phishing, Sperrliste, Erlaubnisliste und Punktbewertung.
Die Punkte und Schwellen sind erfunden und dienen nur dazu, das Zusammenspiel von Regeln zu üben."""
def entscheide(m):
    if m['malware']: return 'Quarantäne', 'Schadsoftware (Erlaubnisliste wirkt nicht)'
    if m['phish_hoch']: return 'Quarantäne', 'Phishing mit hoher Sicherheit (Erlaubnisliste wirkt nicht)'
    if m['absender'] in SPERR: return 'Quarantäne/Ablehnung', 'Absender auf der Sperrliste'
    if m['absender'] in ERLAUBT: return 'Zustellen', 'Absender auf der Erlaubnisliste (Modell: überspringt Punktbewertung)'
    p = 0; grund = []
    if m['spf'] != 'pass': p += 2; grund.append('SPF nicht bestanden')
    if m['dkim'] != 'pass': p += 1; grund.append('DKIM nicht bestanden')
    if m['dmarc'] == 'fail': p += 3; grund.append('DMARC fail')
    if m['massenmail']: p += 2; grund.append('Massenmail')
    if m['link_verdacht']: p += 3; grund.append('verdächtiger Link')
    erg = 'Zustellen' if p < 4 else ('Junk-Ordner' if p < 7 else 'Quarantäne')
    return erg, 'Punkte %d (%s)' % (p, ', '.join(grund) or 'keine Auffälligkeit')
SPERR = {'spam@boese.example.net'}; ERLAUBT = {'chef@partner-a.example.net'}
B = lambda **k: dict(dict(absender='x@fremd.example.net', spf='pass', dkim='pass', dmarc='pass', malware=False, phish_hoch=False, massenmail=False, link_verdacht=False), **k)
FAELLE = [('normale Mail', B()), ('SPF/DKIM fehlen', B(spf='fail', dkim='none')), ('Massenmail mit Link', B(massenmail=True, link_verdacht=True)),
          ('DMARC fail + SPF fail', B(spf='fail', dmarc='fail', dkim='none', massenmail=True)), ('Sperrliste', B(absender='spam@boese.example.net')),
          ('Erlaubnisliste, aber Schadsoftware', B(absender='chef@partner-a.example.net', malware=True)), ('Erlaubnisliste, auffällig', B(absender='chef@partner-a.example.net', spf='fail', dmarc='fail', link_verdacht=True))]
print('%-36s %-22s %s' % ('Fall', 'Ergebnis', 'Begründung'))
for n, m in FAELLE:
    e, g = entscheide(m); print('%-36s %-22s %s' % (n, e, g))
