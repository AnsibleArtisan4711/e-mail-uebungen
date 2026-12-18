# E-Mail-Routing, SMTP und Mail Security

Zwölf Module zu E-Mail-Routing, SMTP und Mail-Sicherheit mit Postfix: Architektur und Zielbild, DNS für Mail, SMTP-Protokoll und Statuscodes, Routing und Transportregeln, Anti-Phishing und Anhangsschutz, SPF/DKIM/DMARC, TLS, Relay-Schutz, DLP und Compliance, Spamabwehr und Zustellbarkeit, Monitoring und Incident Response, Automation, Governance und Migration. Zu jedem Modul gehört eine Übung mit Hintergrund, Grundbegriffen, Aufgaben und nummerierten Schritten (Kommandozeile, ausgeführt mit Postfix 3.8 im Container). Microsoft 365, Exchange und Defender sind nur eingeordnet.

> **Prüfstand, ehrlich:** **Die Kommandozeilenbefehle wurden im Cloud-Container ausgeführt** (Ubuntu 24.04, Postfix 3.8): eigene Postfix-Instanz, SMTP-Dialoge, Routing, Aliase, Anhangs- und Betreffsregeln, SPF/DKIM-Prüfung mit echten Signaturen (BIND als Testzone), TLS mit selbst signiertem Zertifikat, Relay-Tests, Ratenbegrenzung, Archiv, Warteschlangenverwaltung, Rückrollen von Konfigurationen. **Nicht ausgeführt:** Microsoft 365/Exchange Online/Defender, Transportregeln und Connectoren von Exchange, SASL-Anmeldung, Milter (opendkim, opendmarc), öffentliche Blocklisten, MTA-STS, DANE, echte Zustellung ins Internet, Virenscanner und lernende Spamfilter. Die Übungen wurden mit keinem Lernenden erprobt und nicht von einer Fachperson durchgesehen. Offene Punkte: [befehle-nicht-bestaetigt.md](befehle-nicht-bestaetigt.md) und [lehrplan-korrekturen.md](lehrplan-korrekturen.md).

## Umgebung

Eine Linux-Umgebung (Ubuntu 24.04 in VM oder WSL) mit Postfix 3.8, `swaks`, BIND 9, `opendkim-tools`, OpenSSL, Python 3 mit `dkimpy`, `pyspf`, `dnspython`, `git`; Administratorrechte. Einrichtung: [werkzeuge-einrichten.md](werkzeuge-einrichten.md).

## Module

| Nr. | Thema | Dauer | Prio | Prüfstand |
|---|---|---|---|---|
| [01](01-grundlagen-architektur-und-smtp-zielbild/) | Grundlagen, Architektur und SMTP-Zielbild | 6,75 h (9 UE) | 1 | Kommandozeile im Container ausgeführt |
| [02](02-dns-fuer-mail/) | DNS für Mail | 6,75 h (9 UE) | 1 | Kommandozeile im Container ausgeführt |
| [03](03-smtp-protokoll-und-statuscodes/) | SMTP-Protokoll und Statuscodes | 6,75 h (9 UE) | 1 | Kommandozeile im Container ausgeführt |
| [04](04-mailserver-gateways-routing-transportregeln-und-adressen/) | Mailserver, Gateways, Routing, Transportregeln und Adressumschreibung | 6,75 h (9 UE) | 1 | Kommandozeile im Container ausgeführt |
| [05](05-anti-phishing-url-und-attachment-schutz/) | Anti-Phishing, URL- und Attachment-Schutz | 6,75 h (9 UE) | 1 | Regeln ausgeführt; keine Virenprüfung |
| [06](06-spf-dkim-und-dmarc/) | SPF, DKIM und DMARC | 6,75 h (9 UE) | 1 | SPF/DKIM im Container; Milter nicht |
| [07](07-tls-und-zertifikate/) | TLS und Zertifikate | 6,75 h (9 UE) | 1 | TLS im Container; MTA-STS/DANE nicht |
| [08](08-relay-schutz-und-missbrauch/) | Relay-Schutz und Missbrauch | 6,75 h (9 UE) | 1 | Relay-Tests im Container; SASL nicht |
| [09](09-dlp-und-compliance/) | DLP und Compliance | 6,75 h (9 UE) | 1 | Muster und Archiv im Container; Purview nicht |
| [10](10-spamfilter-reputation-und-zustellbarkeit/) | Spamfilter, Reputation und Zustellbarkeit | 6,75 h (9 UE) | 1 | Prüfungen im Container; Blocklisten lokal, Filter Modell |
| [11](11-monitoring-mailflow-incident-response-und-forensik/) | Monitoring, Mailflow, Incident Response und Forensik | 6,75 h (9 UE) | 1 | Kommandozeile im Container ausgeführt |
| [12](12-automation-governance-migration-und-roadmap/) | Automation, Governance, Migration, Kosten, Resilienz und Roadmap | 6,75 h (9 UE) | 2 | Rückrollen und Pilot ausgeführt; Kosten Modell |

Summe: 108 Unterrichtseinheiten zu 45 Minuten (81 Stunden). Priorität 1 = Pflicht, 2 = Vertiefung, 3 = bei Zeit. 

## Weitere Dateien

- [lehrplan.md](lehrplan.md): der überarbeitete Lehrplan mit zwölf Modulen.
- [werkzeuge-einrichten.md](werkzeuge-einrichten.md): Installation, Regeln, Aufräumen.
- [befehle-nicht-bestaetigt.md](befehle-nicht-bestaetigt.md) und [lehrplan-korrekturen.md](lehrplan-korrekturen.md).

## Aufbau eines Moduls

Ordner `NN-kurzname/` mit `README.md` und der Übung `NN.1-kurzname.md` (Hintergrund, Grundbegriffe, Aufgaben, Schritt für Schritt, Hinweise, Kontrollfragen, Musterlösung eingeklappt, Erweiterungen, Quellen).

## Hinweise

- Alle Domänen, Adressen und Inhalte sind erfunden (`example.com`, `partner.example`); es verlässt keine Mail den Rechner.
- Postfix läuft als eigene Instanz auf `127.0.0.1:2525` unter `/tmp/ml-NN`; ein vorhandener System-Postfix bleibt unberührt.
- Die Übungen enthalten Wegwerf-Schlüssel und -Zertifikate; sie gehören nicht in ein Repository oder in den Betrieb.
- Relay- und Missbrauchstests nur gegen den eigenen Laborserver.

## Lizenz

- **Code** (Beispieldateien und Skripte): [MIT-Lizenz](LICENSE)
- **Texte**: [CC BY 4.0](LICENSE-DOCS.md)
- Postfix, Microsoft 365, Exchange und Defender sind Marken oder Produkte ihrer jeweiligen Inhaber. Dieses Repository steht in keiner Verbindung zu ihnen.

Autor: AnsibleArtisan4711
