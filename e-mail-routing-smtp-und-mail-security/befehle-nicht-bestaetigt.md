# Befehle und Aussagen, die nicht bestätigt sind

Prüfliste für den ersten Durchlauf in einer eigenen Umgebung: Befund und Datum eintragen, danach den Hinweis in der Übung entfernen. Legende: **L** = im Labor (Cloud-Container) ausgeführt; **–** = nicht ausgeführt.

| Modul | Befehl oder Aussage | Status | Nächster Schritt |
|---|---|---|---|
| alle | Betrieb im Internet, echte Zustellung, öffentliche DNS-Einträge | – | mit einer eigenen Test-Domain prüfen |
| 01 bis 12 | Postfix-Befehle und -Parameter | L | mit einer anderen Postfix-Version wiederholen |
| 04 | Exchange-Transportregeln und Connectoren | – (nur Beschreibung) | in einem Testmandanten nachbauen |
| 05 | Wirksamkeit gegen echte Schadsoftware, Defender/Safe Links | – (nur Regeln und Skripte) | mit Virenscanner und Sandbox prüfen |
| 06 | Milter (`opendkim`, `opendmarc`), DMARC-Berichte | – (nur Bibliotheken) | mit Milter im Testsystem ausführen |
| 07 | MTA-STS, DANE, TLS-RPT | – (nur Abdruck berechnet) | mit öffentlicher Test-Domain und DNSSEC prüfen |
| 08 | SASL-Anmeldung am MSA | – | mit Dovecot-Anmeldung ausführen |
| 09 | Microsoft Purview, Rechtsfragen der Aufbewahrung | – | mit Rechtsabteilung klären |
| 10 | Öffentliche Blocklisten, lernende Spamfilter | – (lokales Modell) | mit SpamAssassin/rspamd prüfen |
| 11 | Konto sperren, Behördenmeldungen | – | im Notfallverfahren üben |
| 12 | Kosten, Stundensätze, MX-Umstellung | – (erfunden) | durch eigene Zahlen ersetzen |
