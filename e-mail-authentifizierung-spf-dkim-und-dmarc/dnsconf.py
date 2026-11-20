"""Gemeinsame Einstellung: alle Python-Skripte fragen den Test-DNS-Server (dnsmasq, 127.0.0.1:5353).
Im Hyper-V-Labor ersetzt man nameserver und Port durch dns01 (10.39.0.2, Port 53)."""
import dns.resolver

def setup(nameserver='127.0.0.1', port=5353):
    r = dns.resolver.Resolver(configure=False)
    r.nameservers = [nameserver]; r.port = port; r.lifetime = 4
    dns.resolver.default_resolver = r
    return r

def txt(name):
    """Alle TXT-Einträge eines Namens als Liste von Zeichenketten (Teilstrings zusammengesetzt)."""
    try:
        return [''.join(s.decode() for s in a.strings) for a in dns.resolver.default_resolver.resolve(name, 'TXT')]
    except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.resolver.NoNameservers):
        return []
setup()

# pyspf fragt zusätzlich den veralteten Eintragstyp SPF (99) ab, den der Test-DNS-Server nicht beantwortet.
# Dieser Typ ist seit RFC 7208 nicht mehr zu verwenden (Fachwissen); hier wird er übersprungen.
try:
    import spf as _spf
    _orig = _spf.DNSLookup
    def _lookup(name, qtype, *a, **k):
        return [] if qtype == 'SPF' else _orig(name, qtype, *a, **k)
    _spf.DNSLookup = _lookup
except ImportError:
    pass
