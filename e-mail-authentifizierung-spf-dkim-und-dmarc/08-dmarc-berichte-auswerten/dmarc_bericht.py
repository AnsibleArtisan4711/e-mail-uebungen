#!/usr/bin/env python3
"""DMARC-Aggregatbericht (XML) auswerten: Quellen, Mengen, Ergebnisse und Handlungsbedarf.
Aufruf: python3 dmarc_bericht.py beispiel_bericht.xml"""
import sys, datetime, collections
import xml.etree.ElementTree as ET

BEKANNT = {'192.0.2.10': 'eigener Mailserver', '198.51.100.20': 'Newsletter-Dienst (beauftragt)'}   # erfundene Zuordnung
r = ET.parse(sys.argv[1] if len(sys.argv) > 1 else 'beispiel_bericht.xml').getroot()
md, pp = r.find('report_metadata'), r.find('policy_published')
tag = lambda e: datetime.datetime.fromtimestamp(int(e), datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
print('Bericht von %s, Nr. %s' % (md.findtext('org_name'), md.findtext('report_id')))
print('Zeitraum: %s bis %s' % (tag(md.find('date_range/begin').text), tag(md.find('date_range/end').text)))
print('Veröffentlichte Richtlinie für %s: p=%s sp=%s pct=%s adkim=%s aspf=%s' % tuple(pp.findtext(k) for k in ('domain', 'p', 'sp', 'pct', 'adkim', 'aspf')))
print()
print('%-15s %-30s %5s  %-5s %-5s %-9s %s' % ('Quelle (IP)', 'Zuordnung', 'Anz.', 'SPF', 'DKIM', 'DMARC', 'Auth-Domains (SPF / DKIM)'))
gesamt = ok = 0; fehl = collections.Counter()
for rec in r.findall('record'):
    row = rec.find('row'); ip = row.findtext('source_ip'); n = int(row.findtext('count'))
    pe = row.find('policy_evaluated'); spf, dk = pe.findtext('spf'), pe.findtext('dkim')
    dmarc = 'pass' if 'pass' in (spf, dk) else 'fail'
    sd = rec.findtext('auth_results/spf/domain') or '-'; dd = rec.findtext('auth_results/dkim/domain') or '-'
    gesamt += n; ok += n if dmarc == 'pass' else 0
    if dmarc == 'fail': fehl[ip] += n
    print('%-15s %-30s %5d  %-5s %-5s %-9s %s / %s' % (ip, BEKANNT.get(ip, 'unbekannt'), n, spf, dk, dmarc, sd, dd))
print()
print('Mails gesamt: %d, DMARC pass: %d (%.1f %%), fail: %d' % (gesamt, ok, 100.0 * ok / gesamt, gesamt - ok))
print('Handlungsbedarf bei fail:')
for ip, n in fehl.most_common():
    print('  %s (%s, %d Mails): %s' % (ip, BEKANNT.get(ip, 'unbekannt'), n,
          'beauftragter Dienst: DKIM mit eigener Domain (d=example.com) einrichten lassen' if ip in BEKANNT else 'nicht erkannt: vermutlich Fälschung; mit Richtlinie quarantine/reject abwehren'))
