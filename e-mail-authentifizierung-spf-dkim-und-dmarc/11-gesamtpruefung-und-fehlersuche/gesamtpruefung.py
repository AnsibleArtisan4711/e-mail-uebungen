#!/usr/bin/env python3
"""Prüft zugestellte Nachrichten wie ein empfangender Server: SPF, DKIM, DMARC, mit Ergebnis im Stil von Authentication-Results.
Aufruf: python3 gesamtpruefung.py <Maildir/new>"""
import sys, os, re, glob, warnings, email, email.policy; warnings.filterwarnings('ignore')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import dnsconf, mailauth, spf, dkim

def get_txt(n, timeout=5):
    t = dnsconf.txt(n.decode()); return t[0].encode() if t else None

MASS = {'none': 'zustellen (nur melden)', 'quarantine': 'in Quarantäne', 'reject': 'abweisen'}
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*')), key=os.path.getmtime):
    roh = open(f, 'rb').read()
    msg = email.message_from_bytes(roh, policy=email.policy.compat32)
    erste = msg.get_all('Received')[0]            # von Postfix hinzugefügt: Verbindung des Absenders
    ip = re.search(r'\[(\d+\.\d+\.\d+\.\d+)\]', erste).group(1)
    helo = re.search(r'from (\S+)', erste).group(1)
    mailfrom = msg['Return-Path'].strip('<>'); mdom = mailfrom.split('@')[1]
    hfrom = re.search(r'@([\w.-]+)', msg['From']).group(1).lower()
    # Postfix hat Return-Path, X-Original-To, Delivered-To und Received vorangestellt; für DKIM wird ohne diese Zeilen geprüft
    roh2 = re.sub(rb'^(Return-Path|X-Original-To|Delivered-To|Received):.*\n(?:[ \t].*\n)*', b'', roh, flags=re.M).replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
    spf_res, _ = spf.check2(i=ip, s=mailfrom, h=helo)
    dres, ddom = 'none', ''
    if msg['DKIM-Signature']:
        ddom = re.search(r'\bd=([\w.-]+)', msg['DKIM-Signature']).group(1)
        dres = 'pass' if dkim.verify(roh2, dnsfunc=get_txt) else 'fail'
    erg, pol, grund = mailauth.dmarc_auswerten(hfrom, spf_res, mdom, dres, ddom)
    print('Betreff: %s' % msg['Subject'])
    print('  Verbindung von %s, MAIL FROM %s, Header-From %s' % (ip, mailfrom, hfrom))
    print('  spf=%s (%s)  dkim=%s%s  dmarc=%s (p=%s)  -> %s' % (spf_res, mdom, dres, ' (d=%s)' % ddom if ddom else '', erg, pol, MASS.get(pol, '-') if erg == 'fail' else 'zustellen'))
