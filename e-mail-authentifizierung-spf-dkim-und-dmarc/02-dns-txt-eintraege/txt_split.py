#!/usr/bin/env python3
"""TXT-Einträge: ein einzelner Zeichenkettenabschnitt ist auf 255 Zeichen begrenzt; längere Werte (z. B. DKIM-Schlüssel) werden in
mehrere Abschnitte geteilt, die der Empfänger ohne Trennzeichen zusammensetzt.
Aufruf: python3 txt_split.py <Name> <Text>  -> gibt die dnsmasq-Zeile aus"""
import sys

def teile(text, n=255):
    return [text[i:i + n] for i in range(0, len(text), n)]

def dnsmasq_zeile(name, text):
    teile_ = teile(text)
    return 'txt-record=%s,%s' % (name, ','.join('"%s"' % t.replace('"', '\\"') for t in teile_)), [len(t) for t in teile_]

if __name__ == '__main__':
    z, laengen = dnsmasq_zeile(sys.argv[1], sys.argv[2])
    print(z); print('Teillängen:', laengen, file=sys.stderr)
