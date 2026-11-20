#!/usr/bin/env python3
"""Vereinfachtes Entscheidungsmodell für den Mailfluss (KEIN echtes Routing von Exchange Online): akzeptierte Domains, Eingangs- und Ausgangsconnectoren.
Alle Domains, Adressen und Connectoren sind erfunden."""
import ipaddress
AKZEPTIERT = {'example.com': 'autoritativ', 'example.org': 'interner Relay (Postfächer lokal)'}
POSTFAECHER = {'anna@example.com', 'bernd@example.com', 'vertrieb@example.com'}
EINGANG = [{'name': 'Partner A', 'ips': ['192.0.2.0/28'], 'absender_domain': 'partner-a.example.net', 'tls': True}]
AUSGANG = [{'name': 'Zu Partner B', 'domains': ['partner-b.example.net'], 'smarthost': 'relay.partner-b.example.net', 'tls': True}]

def eingehend(ip, absender, ziel, tls):
    d = ziel.split('@')[1]
    if d not in AKZEPTIERT: return 'abgelehnt: Domain nicht akzeptiert (kein Relay)'
    for c in EINGANG:
        if any(ipaddress.ip_address(ip) in ipaddress.ip_network(n) for n in c['ips']):
            if c['tls'] and not tls: return 'abgelehnt: Connector „%s“ verlangt TLS' % c['name']
            if not absender.endswith('@' + c['absender_domain']): return 'abgelehnt: Absenderdomain passt nicht zu Connector „%s“' % c['name']
            return 'angenommen über Connector „%s“ -> Schutzprüfung -> Postfach' % c['name']
    if AKZEPTIERT[d].startswith('interner Relay'): return 'angenommen -> Schutzprüfung -> weiter an lokalen Server'
    if ziel not in POSTFAECHER: return 'abgelehnt: Empfänger unbekannt (5.1.1 Empfänger nicht gefunden)'
    return 'angenommen (öffentlicher Eingang, MX) -> Schutzprüfung -> Postfach'

def ausgehend(ziel):
    d = ziel.split('@')[1]
    for c in AUSGANG:
        if d in c['domains']: return 'über Ausgangsconnector „%s“ an %s (TLS %s)' % (c['name'], c['smarthost'], 'erforderlich' if c['tls'] else 'optional')
    return 'Standard: direkt per MX-Abfrage des Zielservers'

print('Eingehend:')
for ip, ab, zi, tls in [('203.0.113.9', 'x@fremd.example.net', 'anna@example.com', True), ('203.0.113.9', 'x@fremd.example.net', 'unbekannt@example.com', True),
                         ('198.51.100.5', 'x@fremd.example.net', 'anna@example.net', True), ('192.0.2.5', 'chef@partner-a.example.net', 'bernd@example.com', False),
                         ('192.0.2.5', 'chef@partner-a.example.net', 'bernd@example.com', True), ('192.0.2.5', 'x@fremd.example.net', 'bernd@example.com', True),
                         ('203.0.113.9', 'x@fremd.example.net', 'lager@example.org', True)]:
    print('  von %-14s %-27s an %-24s TLS=%-5s -> %s' % (ip, ab, zi, tls, eingehend(ip, ab, zi, tls)))
print('Ausgehend:')
for z in ('kunde@partner-b.example.net', 'kunde@andere.example.net'): print('  an %-28s -> %s' % (z, ausgehend(z)))
