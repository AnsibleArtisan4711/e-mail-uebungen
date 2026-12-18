# Mailserver mit Postfix und Dovecot (P39)

Übungsreihe zum Betrieb eines Mailservers mit Postfix und Dovecot: Mail-Architektur, Postfix-Grundkonfiguration, DNS für E-Mail (MX), Benutzer, Postfächer und Aliase, Dovecot als IMAP-Server, TLS, Authentifizierung und Submission, Relay-Regeln und Warteschlange, Spam- und Missbrauchsschutz im Überblick sowie Protokolle, Fehlersuche und Sicherung. 10 Module, 110 Unterrichtseinheiten zu 45 Minuten, davon 1 Modul mit Priorität 2 (Vertiefung). Die Aufgabentexte und Kontrollfragen stammen aus dem Lehrplan P39 (Reihe „Lehrplan-Prompts“, Datei `P39-mailserver-mit-postfix-und-dovecot.md`) und sind unverändert; Hinweise, Musterlösungen und Ergänzungen sind Teil der Ausarbeitung und gekennzeichnet.

> **Prüfstand, ehrlich:** **In einem Cloud-Container (Ubuntu 24.04) mit privaten Instanzen ausgeführt, nicht unter Hyper-V und nicht mit `systemd`.** Alle Skripte der Module 1 bis 10 wurden mit Postfix 3.8.6, Dovecot 2.3.21, dnsmasq, swaks, OpenSSL und Python 3 ausgeführt; die Ausgaben stehen in den Ordnern `beispiele/`. Nicht ausgeführt: Hyper-V-Labor, `win11` mit E-Mail-Programm, BIND, Spam- und Virenfilter, Zertifikate einer Zertifizierungsstelle. Offene Punkte: [`befehle-nicht-bestaetigt.md`](befehle-nicht-bestaetigt.md); Anmerkungen zum Lehrplan: [`lehrplan-korrekturen.md`](lehrplan-korrekturen.md).

## Umgebung

Drei VMs unter **Hyper-V** (Lehrplan): `dns01` (`10.39.0.2`), `mail01` (`10.39.0.3`), `win11` (`10.39.0.20`) am privaten Switch `Lab-Mail` (`10.39.0.0/24`). Das Labor wurde **nicht** aufgebaut. Die Skripte starten stattdessen **private Instanzen** (`lab.sh`): Postfix auf `127.0.0.1:2525` und `5587`, Dovecot auf `127.0.0.1:1143`, dnsmasq auf `127.0.0.1:5353`, Arbeitsordner `/tmp/p39`. Voraussetzungen im Testrechner: root, `postfix`, `dovecot-core`, `dovecot-imapd`, `dnsmasq`, `swaks`, `openssl`, `netcat`, `dnspython`, `python3`.

## Module

| Nr. | Modul | Zeit | Prüfstand |
|---|---|---|---|
| 01 | [Mail-Architektur: MUA, MTA, MDA und der Weg einer Nachricht](01-mail-architektur/) | 7,5 h | Skript im Container ausgeführt; Labor nicht aufgebaut. |
| 02 | [Postfix-Grundkonfiguration](02-postfix-konfiguration/) | 7,5 h | Skript im Container ausgeführt. |
| 03 | [DNS für E-Mail: MX, A und Namen](03-dns-fuer-e-mail/) | 7,5 h | Skript im Container ausgeführt; BIND-Zone nicht ausgeführt. |
| 04 | [Benutzer, Postfächer und Aliase](04-benutzer-und-postfaecher/) | 9 h | Skript im Container ausgeführt. |
| 05 | [Dovecot als IMAP-Server](05-dovecot-imap/) | 9 h | Skript im Container ausgeführt; E-Mail-Programm auf `win11` nicht geprüft. |
| 06 | [TLS für SMTP und IMAP](06-tls-verschluesselung/) | 9 h | Skript im Container ausgeführt; Zertifikatskette einer Zertifizierungsstelle nicht geprüft. |
| 07 | [Authentifizierung und Submission](07-authentifizierung-submission/) | 9 h | Skript im Container ausgeführt. |
| 08 | [Relay-Regeln und Warteschlange](08-relay-und-warteschlange/) | 9 h | Skript im Container ausgeführt. |
| 09 | [Spam- und Missbrauchsschutz im Überblick](09-spam-und-missbrauchsschutz/) (Priorität 2) | 7,5 h | Skript im Container ausgeführt; externe Filter nicht ausgeführt. |
| 10 | [Protokolle, Fehlersuche und Sicherung](10-logs-fehlersuche-und-sicherung/) | 7,5 h | Skripte im Container ausgeführt. |

Summe 82,5 Stunden.

## Weitere Dateien

- [werkzeuge-einrichten.md](werkzeuge-einrichten.md): Ausstattung für das Labor.
- [befehle-nicht-bestaetigt.md](befehle-nicht-bestaetigt.md) und [lehrplan-korrekturen.md](lehrplan-korrekturen.md).
- Seit dem 18.12.2026 hat jedes Modul „Hintergrund“ und „Schritt für Schritt“ mit der Kennzeichnung ausgeführt oder nicht ausgeführt je Aufgabe; Hyper-V, Thunderbird, BIND, Spam- und Virenfilter sind ausdrücklich nicht ausgeführt.

## Aufbau eines Moduls

Ordner `NN-kurzname/` mit `README.md`, der Übung `NN.1-….md` (Lernziele, Voraussetzungen, Grundbegriffe, Aufgaben, Hinweise, Kontrollfragen, einklappbare Musterlösung, Erweiterungen, Quellen), den Skripten und Beispieldaten des Moduls und einem Ordner `beispiele/` mit den echten Ausgaben der Läufe. Die Skripte der Module liegen im jeweiligen Modulordner und binden `../lab.sh` ein.

## Hinweise

- Die Skripte legen die Konten `t39alice` und `t39bob` an und entfernen sie am Ende (`lab_down`). Sie starten und beenden Postfix, Dovecot und dnsmasq; **nicht auf einem produktiven Mailserver ausführen.**
- Es wird nur die reservierte Beispiel-Domain `example.com` (und `example.net`, `example.org` als Ziele) verwendet; Nachrichten verlassen den Rechner nicht (`transport_maps` lenkt `example.net` auf einen geschlossenen Port).
- Die Passwörter in `lab.sh` (`pw-alice`, `pw-bob`) sind Testwerte und stehen im Klartext. **Niemals für echte Konten verwenden.**
- Das Skript in Modul 8 stellt `mynetworks` kurzzeitig auf `0.0.0.0/0` (offenes Relay); das geschieht nur in der privaten Testinstanz auf `127.0.0.1`.

## Lizenz

- Skripte: MIT, siehe [`LICENSE`](LICENSE)
- Texte: CC BY 4.0, siehe [`LICENSE-DOCS.md`](LICENSE-DOCS.md)

*Lizenz: Text CC BY 4.0, Skripte MIT, siehe `LICENSE-DOCS.md` und `LICENSE` im Kursordner. Alle Personen, Firmen, Zahlen und Termine sind frei erfunden. Windows und Windows Server sind Marken der Microsoft Corporation; dieses Dokument steht in keiner Verbindung zu Microsoft.*
