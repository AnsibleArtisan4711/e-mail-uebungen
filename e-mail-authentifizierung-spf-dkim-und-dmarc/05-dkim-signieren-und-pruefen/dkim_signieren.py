#!/usr/bin/env python3
"""DKIM: Nachricht signieren (dkimpy), Signatur lesen und prüfen; Veränderungen und fehlender Schlüssel.
Aufruf: python3 dkim_signieren.py <Schlüsselordner> <Selektor>"""
import sys, os, re, io, logging
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dnsconf, dkim

keydir, sel = sys.argv[1], sys.argv[2]
priv = open(os.path.join(keydir, sel + '.private'), 'rb').read()
MSG = (b'From: Anna <anna@example.com>\r\nTo: Bob <bob@example.net>\r\nSubject: Quartalsbericht\r\n'
       b'Date: Fri, 20 Nov 2026 06:00:00 +0100\r\nMessage-ID: <t1@example.com>\r\n\r\nHallo Bob,\r\nanbei der Bericht.\r\n')

def get_txt(name, timeout=5):
    t = dnsconf.txt(name.decode())
    return t[0].encode() if t else None

def pruefen(msg):
    log = io.StringIO(); lg = logging.getLogger('d' + str(id(log))); lg.setLevel(logging.INFO); lg.addHandler(logging.StreamHandler(log))
    ok = dkim.verify(msg, logger=lg, dnsfunc=get_txt)
    grund = [z for z in log.getvalue().splitlines() if z.strip()]
    return ok, (grund[0][:90] if grund else ('' if ok else 'Signatur stimmt nicht mit den signierten Kopfzeilen überein'))

sig = dkim.sign(MSG, sel.encode(), b'example.com', priv, include_headers=[b'from', b'to', b'subject', b'date', b'message-id'])
signed = sig + MSG
print('Signatur-Kopfzeile (b= und bh= gekürzt):')
for teil in sig.decode().replace('\r\n\t', ' ').replace('\r\n ', ' ').strip().split('; '):
    k, _, v = teil.partition('=')
    k = k.replace('DKIM-Signature: ', '').strip()
    print('  %-3s = %s' % (k, v[:36] + ('…' if len(v) > 36 else '')))
print()
FAELLE = [
  ('unverändert', signed),
  ('Text im Body verändert', signed.replace(b'anbei der Bericht.', b'anbei der Bericht!')),
  ('Betreff verändert (signierter Header)', signed.replace(b'Subject: Quartalsbericht', b'Subject: Dringend')),
  ('Zusatzzeile eingefügt (nicht signiert)', b'X-Spam-Check: nein\r\n' + signed),
  ('Fußzeile angehängt (z. B. Mailingliste)', signed + b'\r\n-- \r\nBitte nicht drucken.\r\n'),
]
print('%-42s %-8s %s' % ('Fall', 'Ergebnis', 'Hinweis aus dkimpy'))
for name, m in FAELLE:
    ok, g = pruefen(m); print('%-42s %-8s %s' % (name, 'pass' if ok else 'fail', g))
other = dkim.sign(MSG, b'nokey', b'example.com', priv) + MSG
ok, g = pruefen(other); print('%-42s %-8s %s' % ('Selektor ohne Schlüssel im DNS', 'pass' if ok else 'fail', g))
