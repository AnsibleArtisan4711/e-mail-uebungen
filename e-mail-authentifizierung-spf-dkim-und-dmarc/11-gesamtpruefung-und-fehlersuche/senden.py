#!/usr/bin/env python3
"""Erzeugt drei Testnachrichten und liefert sie über SMTP an den privaten Postfix (127.0.0.1:2525) aus.
A: echte, signierte Nachricht von example.com; B: gefälschte Nachricht (From example.com, Umschlag example.org, ohne Signatur);
C: signierte Nachricht, der eine Mailingliste eine Fußzeile angehängt hat (Signatur ungültig).
Aufruf: python3 senden.py <Schlüsselordner> <Selektor>"""
import sys, smtplib, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dkim

keydir, sel = sys.argv[1], sys.argv[2]
priv = open(os.path.join(keydir, sel + '.private'), 'rb').read()
def nachricht(nr, von, an, betreff, text):
    return ('From: %s\r\nTo: %s\r\nSubject: %s\r\nDate: Fri, 20 Nov 2026 06:00:00 +0100\r\nMessage-ID: <t%d@example.com>\r\n\r\n%s\r\n'
            % (von, an, betreff, nr, text)).encode()
def signiert(m): return dkim.sign(m, sel.encode(), b'example.com', priv) + m

A = signiert(nachricht(1, 'Anna <anna@example.com>', 't38alice@example.com', 'A echte Nachricht', 'Hallo, das ist echt.'))
B = nachricht(2, 'Chef <chef@example.com>', 't38alice@example.com', 'B gefaelschte Nachricht', 'Bitte sofort ueberweisen (Testtext).')
C = signiert(nachricht(3, 'Anna <anna@example.com>', 't38alice@example.com', 'C ueber Mailingliste', 'Hallo Liste.')) + b'\r\n-- \r\nFusszeile der Mailingliste\r\n'
for (umschlag, m) in (('anna@example.com', A), ('zufall@example.org', B), ('anna@example.com', C)):
    with smtplib.SMTP('127.0.0.1', 2525, local_hostname='client.example.net') as s:
        s.sendmail(umschlag, ['t38alice@example.com'], m)
print('3 Nachrichten zugestellt')
