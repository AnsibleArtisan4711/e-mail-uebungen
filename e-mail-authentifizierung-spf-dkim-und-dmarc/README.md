# E-Mail-Authentifizierung: SPF, DKIM und DMARC (P38)

Übungsreihe zur E-Mail-Authentifizierung: Absenderfälschung, DNS-TXT-Einträge, SPF (Aufbau, Auswertung, Grenze von zehn Abfragen), DKIM (Signieren, Prüfen, Selektoren und Schlüsselwechsel), DMARC (Richtlinie, Ausrichtung, Berichte), schrittweise Einführung, ARC und BIMI im Überblick sowie eine Gesamtprüfung mit echter Zustellung. 11 Module, 110 Unterrichtseinheiten zu 45 Minuten, davon 1 Modul mit Priorität 2 (Vertiefung). Die Aufgabentexte und Kontrollfragen stammen aus dem Lehrplan P38 (Reihe „Lehrplan-Prompts“, Datei `P38-e-mail-authentifizierung-spf-dkim-und-dmarc.md`) und sind unverändert; Hinweise, Musterlösungen und Ergänzungen sind Teil der Ausarbeitung und gekennzeichnet.

> **Prüfstand, ehrlich:** **In einem Cloud-Container (Ubuntu 24.04) mit privaten Instanzen ausgeführt, nicht unter Hyper-V.** Alle Skripte der Module 1 bis 11 wurden mit Postfix 3.8.6, dnsmasq, pyspf 2.0.14, dkimpy 1.1.8, `opendkim-genkey`, swaks und Python 3 ausgeführt; die Ausgaben stehen in den Ordnern `beispiele/`. Nicht ausgeführt: Hyper-V-Labor, BIND, Exchange Online, echte DMARC-Berichte, ARC-Signaturprüfung. Offene Punkte: [`befehle-nicht-bestaetigt.md`](befehle-nicht-bestaetigt.md); Anmerkungen zum Lehrplan: [`lehrplan-korrekturen.md`](lehrplan-korrekturen.md).

## Umgebung

Zwei VMs unter **Hyper-V** (Lehrplan): `dns01` (`10.38.0.2`) und `mail01` (`10.38.0.3`) am privaten Switch `Lab-Auth` (`10.38.0.0/24`). Das Labor wurde **nicht** aufgebaut. Die Skripte starten stattdessen **private Instanzen** (`lab.sh`): dnsmasq auf `127.0.0.1:5353` (Python über `dnsconf.py`), Postfix auf `127.0.0.1:2525`, Arbeitsordner `/tmp/p38`. Voraussetzungen im Testrechner: root, `postfix`, `dnsmasq`, `swaks`, `opendkim-tools`, `openssl`, `netcat`, Python 3 mit `pyspf`, `dkimpy`, `dnspython`.

## Module

| Nr. | Modul | Zeit | Prüfstand |
|---|---|---|---|
| 01 | [Warum Absender gefälscht werden können](01-absender-faelschung/) | 7,5 h | Skript im Container ausgeführt. |
| 02 | [DNS-TXT-Einträge für E-Mail](02-dns-txt-eintraege/) | 6 h | Skript im Container ausgeführt. |
| 03 | [SPF: Aufbau und Auswertung](03-spf-grundlagen/) | 9 h | Skript im Container ausgeführt; `temperror` nicht ausgelöst. |
| 04 | [SPF in der Praxis: Grenze von zehn Abfragen](04-spf-in-der-praxis/) | 7,5 h | Skript im Container ausgeführt; Zähler vereinfacht. |
| 05 | [DKIM: Signieren und Prüfen](05-dkim-signieren-und-pruefen/) | 9 h | Skript im Container ausgeführt; Exchange Online nicht geprüft. |
| 06 | [DKIM im Betrieb: Selektoren und Schlüsselwechsel](06-dkim-betrieb-und-schluesselwechsel/) | 7,5 h | Skript im Container ausgeführt. |
| 07 | [DMARC: Richtlinie und Ausrichtung](07-dmarc-richtlinie-und-ausrichtung/) | 9 h | Skript im Container ausgeführt; Public Suffix List nicht verwendet. |
| 08 | [DMARC-Berichte auswerten](08-dmarc-berichte-auswerten/) | 7,5 h | Skript im Container ausgeführt; Berichtsformat nicht am Standard geprüft. |
| 09 | [Schrittweise Einführung und typische Fehler](09-schrittweise-einfuehrung/) | 7,5 h | Skript im Container ausgeführt; Daten erfunden. |
| 10 | [ARC und BIMI im Überblick](10-arc-und-bimi-im-ueberblick/) (Priorität 2) | 4,5 h | Skript im Container ausgeführt; Aussagen zu ARC/BIMI nicht bestätigt. |
| 11 | [Gesamtprüfung und Fehlersuche](11-gesamtpruefung-und-fehlersuche/) | 7,5 h | Skript im Container ausgeführt. |

Summe 82,5 Stunden.

## Weitere Dateien

- [werkzeuge-einrichten.md](werkzeuge-einrichten.md): Ausstattung für das Labor.
- [befehle-nicht-bestaetigt.md](befehle-nicht-bestaetigt.md) und [lehrplan-korrekturen.md](lehrplan-korrekturen.md).
- Seit dem 18.12.2026 hat jedes Modul „Hintergrund“ und „Schritt für Schritt“ mit der Kennzeichnung ausgeführt oder nicht ausgeführt je Aufgabe; Hyper-V, BIND, Exchange Online und ARC-Signaturprüfung sind ausdrücklich nicht ausgeführt.

## Aufbau eines Moduls

Ordner `NN-kurzname/` mit `README.md`, der Übung `NN.1-….md` (Lernziele, Voraussetzungen, Grundbegriffe, Aufgaben, Hinweise, Kontrollfragen, einklappbare Musterlösung, Erweiterungen, Quellen), den Skripten und Beispieldaten des Moduls und einem Ordner `beispiele/` mit den echten Ausgaben der Läufe. Die Skripte der Module liegen im jeweiligen Modulordner und binden `../lab.sh`, `../dnsconf.py` bzw. `../mailauth.py` ein.

## Hinweise

- Die Skripte legen die Konten `t38alice` und `t38bob` an und entfernen sie am Ende (`lab_down`). Sie starten und beenden Postfix, Dovecot und dnsmasq; **nicht auf einem produktiven Rechner ausführen.**
- Es wird nur die reservierte Beispiel-Domain `example.com` (mit `example.net` und `example.org`) verwendet; **keine** echte Domain und kein echter DNS-Eintrag wird verändert, und es werden keine Nachrichten nach außen gesendet.
- Die Schlüssel entstehen bei jedem Lauf neu; die Ausgaben mit Schlüsselwerten (Signaturen, Hashes) unterscheiden sich von Lauf zu Lauf.
- Die Fälschung in Modul 1 und 11 ist ein Test im eigenen Labor mit erfundenen Adressen; nicht gegen fremde Empfänger einsetzen.

## Lizenz

- Skripte: MIT, siehe [`LICENSE`](LICENSE)
- Texte: CC BY 4.0, siehe [`LICENSE-DOCS.md`](LICENSE-DOCS.md)

*Lizenz: Text CC BY 4.0, Skripte MIT, siehe `LICENSE-DOCS.md` und `LICENSE` im Kursordner. Alle Personen, Firmen, Zahlen und Termine sind frei erfunden. Windows und Windows Server sind Marken der Microsoft Corporation; dieses Dokument steht in keiner Verbindung zu Microsoft.*
