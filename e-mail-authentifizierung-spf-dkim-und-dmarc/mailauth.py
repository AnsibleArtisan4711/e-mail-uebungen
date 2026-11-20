"""Gemeinsame Hilfsfunktionen der Übungsreihe: DMARC-Eintrag suchen und Ausrichtung (Alignment) bewerten.
Vereinfachung: Die Organisationsdomain wird als die letzten zwei Namensteile bestimmt. Echte Implementierungen verwenden die
Public Suffix List (z. B. `co.uk`); diese Liste wird hier nicht verwendet."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dnsconf

def org_domain(d):
    t = d.lower().rstrip('.').split('.')
    return '.'.join(t[-2:])

def tags(text):
    return {k.strip(): v.strip() for k, v in (p.split('=', 1) for p in text.split(';') if '=' in p)}

def dmarc_policy(domain):
    """Sucht _dmarc.<Domain>, danach _dmarc.<Organisationsdomain>. Liefert (Tags, Fundort, wirksame Richtlinie) oder None."""
    for name, quelle in ((domain, 'Domain'), (org_domain(domain), 'Organisationsdomain')):
        if quelle == 'Organisationsdomain' and name == domain: break
        for t in dnsconf.txt('_dmarc.' + name):
            if t.lower().startswith('v=dmarc1'):
                tg = tags(t); p = tg.get('p', 'none')
                if quelle == 'Organisationsdomain' and 'sp' in tg: p = tg['sp']
                return tg, '_dmarc.' + name, p
    return None

def aligned(d1, d2, modus):
    d1, d2 = d1.lower(), d2.lower()
    return d1 == d2 if modus == 's' else org_domain(d1) == org_domain(d2)

def dmarc_auswerten(header_from, spf_res, spf_dom, dkim_res, dkim_dom):
    """Gibt (Ergebnis, Richtlinie, Begründung) zurück. Ergebnis: pass, fail oder none (kein DMARC-Eintrag)."""
    pol = dmarc_policy(header_from)
    if not pol: return 'none', '-', 'kein DMARC-Eintrag'
    tg, wo, p = pol
    aspf, adkim = tg.get('aspf', 'r'), tg.get('adkim', 'r')
    spf_ok = spf_res == 'pass' and bool(spf_dom) and aligned(header_from, spf_dom, aspf)
    dkim_ok = dkim_res == 'pass' and bool(dkim_dom) and aligned(header_from, dkim_dom, adkim)
    grund = 'SPF %s%s, DKIM %s%s' % ('ausgerichtet' if spf_ok else ('nicht ausgerichtet' if spf_res == 'pass' else spf_res), '', 'ausgerichtet' if dkim_ok else ('nicht ausgerichtet' if dkim_res == 'pass' else dkim_res), '')
    return ('pass' if (spf_ok or dkim_ok) else 'fail'), p, grund
