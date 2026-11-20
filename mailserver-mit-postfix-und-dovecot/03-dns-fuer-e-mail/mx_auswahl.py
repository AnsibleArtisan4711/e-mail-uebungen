#!/usr/bin/env python3
"""MX-Abfrage und Auswahl des Zielservers (kleine Nachbildung der Logik eines sendenden MTA).
Fragt den Test-DNS-Server (dnsmasq, 127.0.0.1:5353) und sortiert nach Priorität (kleinere Zahl = bevorzugt)."""
import dns.resolver, sys

def server():
    r = dns.resolver.Resolver(configure=False); r.nameservers = ['127.0.0.1']; r.port = 5353; return r

def mx_liste(domain):
    r = server()
    try:
        antw = r.resolve(domain, 'MX')
    except dns.resolver.NoAnswer:
        return [(0, domain + '.', 'impliziter MX (kein MX-Eintrag, der A-Eintrag wird verwendet)')]
    return sorted((a.preference, str(a.exchange), 'MX') for a in antw)

for d in sys.argv[1:] or ['example.com', 'kein-mx.example.com']:
    print('Domain:', d)
    try:
        for pref, host, art in mx_liste(d):
            try: ip = ', '.join(str(a) for a in server().resolve(host.rstrip('.'), 'A'))
            except Exception as e: ip = 'keine Adresse (%s)' % type(e).__name__
            print('  Priorität %-3d %-22s -> %s   [%s]' % (pref, host, ip, art))
    except Exception as e:
        print('  Fehler:', type(e).__name__)
