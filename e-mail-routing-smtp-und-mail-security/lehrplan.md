# Lehrplan: E-Mail-Routing, SMTP & Mail Security

| Eigenschaft | Details |
| :--- | :--- |
| **Zielgruppe** | Systemadministratoren und Support-Mitarbeitende, die Mailsysteme betreiben oder absichern (Raum Österreich/EU) |
| **Vorkenntnisse** | Linux-Kommandozeile, DNS-Grundlagen, Python-Grundlagen |
| **Gesamtumfang** | 12 Module, 108 UE (zu 45 Minuten; 81 Stunden) |
| **Fokus-Technologien** | Postfix 3.8, SMTP, SPF/DKIM/DMARC, TLS, Relay-Schutz, DLP, Zustellbarkeit, Monitoring und Vorfallbearbeitung |
| **Thematische Abgrenzung (Out of Scope)** | Kein Betrieb im Internet, keine echte Zustellung, keine Rechtsberatung, kein Exchange-Aufbau. Phishing- und Relay-Tests nur im eigenen Labor. |

## A. Kursübersicht & Metadaten

### 1. Tabellarische Gesamtübersicht (Master-Tabelle)

| Modul-Nr. | Modultitel | Priorität (1/2/3) | Stunden (UE) |
|---|---|---|---|
| 1 | Grundlagen, Architektur und SMTP-Zielbild | 1 | 9 |
| 2 | DNS für Mail | 1 | 9 |
| 3 | SMTP-Protokoll und Statuscodes | 1 | 9 |
| 4 | Mailserver, Gateways, Routing, Transportregeln und Adressumschreibung | 1 | 9 |
| 5 | Anti-Phishing, URL- und Attachment-Schutz | 1 | 9 |
| 6 | SPF, DKIM und DMARC | 1 | 9 |
| 7 | TLS und Zertifikate | 1 | 9 |
| 8 | Relay-Schutz und Missbrauch | 1 | 9 |
| 9 | DLP und Compliance | 1 | 9 |
| 10 | Spamfilter, Reputation und Zustellbarkeit | 1 | 9 |
| 11 | Monitoring, Mailflow, Incident Response und Forensik | 1 | 9 |
| 12 | Automation, Governance, Migration, Kosten, Resilienz und Roadmap | 2 | 9 |
| **Gesamt** | 12 Module | | **108** |

### 2. Quellen

**Verwendet:** die Excel-Vorlage „Lehrplan - E-Mail-Routing, SMTP & Mail Security.xlsx“ (Modul- und Detail-Blatt). **Nicht gelesen:** RFC 5321, 7208, 6376, 7489, Postfix-Handbuch. Aussagen zu Protokollen und Betrieb sind Allgemeinwissen; alle Ausgaben stammen aus Läufen im Container.

### 3. Labor-Setup & Rahmenbedingungen

Eine Linux-Umgebung (Ubuntu 24.04 in VM oder WSL) mit Postfix 3.8; keine echte Domäne, kein Exchange.

## B. Detaillierter Modulaufbau

### Modul 1: Grundlagen, Architektur und SMTP-Zielbild
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: die Rollen im E-Mail-Fluss (MUA, MSA, MTA, MDA, MX) benennen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine eigene Postfix-Instanz im Labor aufbauen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine Nachricht senden und ihren Weg im Protokoll und in den Kopfzeilen verfolgen.
  * Nach Abschluss dieses Moduls kann der Lernende: das Zielbild einer Mail-Architektur skizzieren.
* **Voraussetzungen:** Linux-Kommandozeile, Grundkenntnisse in Netzwerk und DNS.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 1.1 | Rollen im Mailfluss | 1.5 |
| 1.2 | SMTP, IMAP, POP3 im Überblick | 1 |
| 1.3 | Weg einer Nachricht | 1.5 |
| 1.4 | Labor mit Postfix | 1 |
| 1.5 | Kopfzeilen lesen | 1 |
| 1.6 | Zielbild: Gateway und interner Server | 1 |
| 1.7 | Cloud und lokale Systeme einordnen | 1 |
| 1.8 | Fehlersuche: Nachricht kommt nicht an | 1 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Labor aufbauen:** Starte eine eigene Postfix-Instanz auf `127.0.0.1:2525`.
2. **Nachricht senden:** Sende eine Test-Mail an `anna@example.com`.
3. **Zustellung prüfen:** Finde die Nachricht im Postfach und lies die Kopfzeilen.
4. **Protokoll lesen:** Verfolge die Nachricht im Mail-Log.
5. **Rollen zuordnen:** Ordne Komponenten ihren Rollen zu.

Die ausgearbeitete Übung mit Schritten steht in `01-grundlagen-architektur-und-smtp-zielbild/01.1-grundlagen-architektur-und-smtp-zielbild.md`.

#### Kontrollfragen
1. Was tut ein MTA im Unterschied zum MSA?
2. Wozu dient der MX-Eintrag?
3. Wo steht, welchen Weg die Nachricht genommen hat?
4. Warum läuft das Labor auf Port 2525?

---

### Modul 2: DNS für Mail
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: mX-, A-, PTR- und TXT-Einträge für Mail anlegen und abfragen.
  * Nach Abschluss dieses Moduls kann der Lernende: die Auswahl des Zielservers nach MX-Priorität nachvollziehen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine fehlerhafte MX-Konfiguration erkennen.
  * Nach Abschluss dieses Moduls kann der Lernende: die Bedeutung des Reverse-Eintrags (PTR) erklären.
* **Voraussetzungen:** Modul 01; DNS-Grundlagen.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 2.1 | MX und Priorität | 1.5 |
| 2.2 | A- und AAAA-Einträge | 1 |
| 2.3 | PTR und Reverse-Zonen | 1.5 |
| 2.4 | TXT-Einträge im Überblick | 1 |
| 2.5 | Sekundär-MX | 1 |
| 2.6 | Zonen prüfen | 1 |
| 2.7 | TTL und Änderungen | 1 |
| 2.8 | Fehlersuche: MX-Fehler | 1 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Zonen anlegen:** Lege Vorwärts- und Reverse-Zone an und starte `named`.
2. **MX abfragen:** Frage die MX-Einträge ab.
3. **Zielreihenfolge:** Bestimme die Reihenfolge der Zustellversuche.
4. **Reverse:** Frage den PTR-Eintrag ab.
5. **MX auf CNAME:** Erzeuge den Fehler und lies die Meldung.

Die ausgearbeitete Übung mit Schritten steht in `02-dns-fuer-mail/02.1-dns-fuer-mail.md`.

#### Kontrollfragen
1. Welcher MX wird zuerst versucht?
2. Was passiert ohne MX-Eintrag?
3. Warum darf ein MX-Ziel kein CNAME sein?
4. Wozu dient der PTR-Eintrag?

---

### Modul 3: SMTP-Protokoll und Statuscodes
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: eine SMTP-Sitzung von Hand führen und lesen.
  * Nach Abschluss dieses Moduls kann der Lernende: antwortcodes (2xx, 4xx, 5xx) und erweiterte Statuscodes deuten.
  * Nach Abschluss dieses Moduls kann der Lernende: temporären und dauerhaften Fehler unterscheiden.
  * Nach Abschluss dieses Moduls kann der Lernende: die Warteschlange und das Wiederholen beobachten.
* **Voraussetzungen:** Modul 01.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 3.1 | Befehle und Antworten | 1.5 |
| 3.2 | Umschlag und Kopf | 1 |
| 3.3 | Statuscodes | 1.5 |
| 3.4 | SMTP-Erweiterungen (ESMTP) | 1 |
| 3.5 | Warteschlange und Wiederholung | 1 |
| 3.6 | Bounces | 1 |
| 3.7 | Greylisting | 1 |
| 3.8 | Fehlersuche: SMTP-Dialog lesen | 1 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Labor:** Starte das Labor.
2. **Sitzung von Hand:** Führe eine SMTP-Sitzung mit Python-Sockets.
3. **Unbekannter Empfänger:** Beobachte den dauerhaften Fehler.
4. **Codes einordnen:** Klassifiziere Antworten automatisch.
5. **Temporärer Fehler:** Beobachte Zurückstellen und erneuten Versuch.

Die ausgearbeitete Übung mit Schritten steht in `03-smtp-protokoll-und-statuscodes/03.1-smtp-protokoll-und-statuscodes.md`.

#### Kontrollfragen
1. Wofür steht ein 4xx, wofür ein 5xx?
2. Worin unterscheiden sich Umschlag und Kopf?
3. Was geschieht mit einer Nachricht bei 450?
4. Wozu dient `EHLO`?

---

### Modul 4: Mailserver, Gateways, Routing, Transportregeln und Adressumschreibung
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: zustellung an eine Fremddomäne über eine Transportregel steuern.
  * Nach Abschluss dieses Moduls kann der Lernende: aliase und Verteilerlisten einrichten.
  * Nach Abschluss dieses Moduls kann der Lernende: absenderadressen umschreiben.
  * Nach Abschluss dieses Moduls kann der Lernende: konfigurationen prüfen und Fehler in `postfix check` lesen.
* **Voraussetzungen:** Modul 01 und 03.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 4.1 | Routingentscheidung | 1.5 |
| 4.2 | Transportregeln und Smarthost | 1.5 |
| 4.3 | Aliase und Verteilerlisten | 1 |
| 4.4 | Adressen umschreiben | 1 |
| 4.5 | Gateway-Topologien | 1 |
| 4.6 | Konfiguration prüfen | 1 |
| 4.7 | Exchange-Entsprechungen (nur Überblick) | 1 |
| 4.8 | Fehlersuche: falscher Zustellweg | 1 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Labor und Empfänger:** Starte Labor und Sink.
2. **Transportregel:** Leite `partner.example` an den Sink.
3. **Verteilerliste:** Lege `info@example.com` an.
4. **Absender umschreiben:** Schreibe interne Absender um.
5. **Konfiguration prüfen:** Finde einen Konfigurationsfehler.

Die ausgearbeitete Übung mit Schritten steht in `04-mailserver-gateways-routing-transportregeln-und-adressen/04.1-mailserver-gateways-routing-transportregeln-und-adressen.md`.

#### Kontrollfragen
1. Was bewirkt `transport_maps`?
2. Wie unterscheiden sich Alias und Umschreiben?
3. Warum `postmap` nach jeder Änderung?
4. Wofür braucht man `postfix check`?

---

### Modul 5: Anti-Phishing, URL- und Attachment-Schutz
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: gefährliche Anhänge mit Postfix-Regeln abweisen.
  * Nach Abschluss dieses Moduls kann der Lernende: verdächtige Betreffzeilen festhalten (`HOLD`).
  * Nach Abschluss dieses Moduls kann der Lernende: links mit abweichendem Anzeigetext und ähnlich aussehende Domänen erkennen.
  * Nach Abschluss dieses Moduls kann der Lernende: doppelte Dateiendungen und falsche Typangaben in Anhängen finden.
* **Voraussetzungen:** Modul 01 bis 04.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 5.1 | Bedrohungsbild Phishing und Schadsoftware | 1.5 |
| 5.2 | Kopfzeilen- und MIME-Regeln | 1.5 |
| 5.3 | `HOLD`, `REJECT`, `WARN` | 1 |
| 5.4 | Linkprüfung | 1.5 |
| 5.5 | Anhangsanalyse | 1 |
| 5.6 | Grenzen regelbasierter Prüfung | 1 |
| 5.7 | Cloud-Dienste (nur Überblick) | 1 |
| 5.8 | Fehlersuche: Fehlalarme | 0.5 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Regeln anlegen:** Weise ausführbare Anhänge ab und halte verdächtige Betreffzeilen an.
2. **Anhang testen:** Sende einen harmlosen und einen verbotenen Anhang.
3. **Betreff halten und freigeben:** Beobachte `HOLD` und gib frei.
4. **Links prüfen:** Prüfe HTML-Mails mit einem Skript.
5. **Anhänge analysieren:** Erkenne Doppelendungen und Typabweichungen.

Die ausgearbeitete Übung mit Schritten steht in `05-anti-phishing-url-und-attachment-schutz/05.1-anti-phishing-url-und-attachment-schutz.md`.

#### Kontrollfragen
1. Was bewirkt `REJECT` im Unterschied zu `HOLD`?
2. Warum reicht die Prüfung der Dateiendung nicht?
3. Woran erkennt man eine Look-alike-Domäne?
4. Was ist eine Doppelendung?

---

### Modul 6: SPF, DKIM und DMARC
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: sPF-, DKIM- und DMARC-Einträge in einer Testzone anlegen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine SPF-Prüfung für verschiedene Absenderadressen durchführen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine Nachricht mit DKIM signieren und die Signatur prüfen.
  * Nach Abschluss dieses Moduls kann der Lernende: die DMARC-Ausrichtung (Alignment) entscheiden.
* **Voraussetzungen:** Modul 02 und 03.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 6.1 | SPF | 1.5 |
| 6.2 | DKIM | 1.5 |
| 6.3 | DMARC und Ausrichtung | 1.5 |
| 6.4 | Einführung in Stufen | 1 |
| 6.5 | Weiterleitungen und Listen | 1 |
| 6.6 | Berichte (`rua`, `ruf`) | 1 |
| 6.7 | Anbindung an den Mailserver (nur Überblick) | 1 |
| 6.8 | Fehlersuche: SPF/DKIM-Fehler | 0.5 |

*Summe der Einheiten: 9 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Zone mit SPF, DKIM, DMARC:** Erzeuge einen DKIM-Schlüssel und lege die Testzone an.
2. **SPF prüfen:** Prüfe zwei Absender-Server.
3. **DKIM signieren und prüfen:** Signiere und prüfe, auch mit verändertem Text.
4. **DMARC entscheiden:** Bewerte vier Fälle.
5. **Eintrag prüfen:** Prüfe die Einträge auf Fehler.

Die ausgearbeitete Übung mit Schritten steht in `06-spf-dkim-und-dmarc/06.1-spf-dkim-und-dmarc.md`.

#### Kontrollfragen
1. Was prüft SPF, was DKIM?
2. Was bedeutet Ausrichtung?
3. Warum scheitert DKIM nach einer Änderung des Textes?
4. Wann greift die DMARC-Richtlinie?

---

### Modul 7: TLS und Zertifikate
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: opportunistisches und erzwungenes TLS bei Postfix unterscheiden.
  * Nach Abschluss dieses Moduls kann der Lernende: einen STARTTLS-Verbindungsaufbau prüfen.
  * Nach Abschluss dieses Moduls kann der Lernende: das Verhalten bei fehlendem TLS auf der Gegenseite beobachten.
  * Nach Abschluss dieses Moduls kann der Lernende: zertifikatslaufzeit überwachen und einen TLSA-Eintrag erzeugen.
* **Voraussetzungen:** Modul 03.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 7.1 | STARTTLS und Sicherheitsstufen | 1.5 |
| 7.2 | Zertifikate und Namen | 1.5 |
| 7.3 | Eingehend: Zwang und Folgen | 1 |
| 7.4 | Ausgehend: Richtlinien je Partner | 1 |
| 7.5 | Protokollversionen und Cipher | 1 |
| 7.6 | MTA-STS und DANE (Überblick) | 1 |
| 7.7 | Erneuerung und Überwachung | 1 |
| 7.8 | Fehlersuche: TLS-Fehler im Protokoll | 0.5 |

*Summe der Einheiten: 8.5 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Zertifikat und Server:** Erzeuge ein Zertifikat und starte Postfix mit TLS (`may`).
2. **TLS prüfen:** Verbinde mit STARTTLS und lies Protokoll und Cipher.
3. **TLS erzwingen:** Setze `encrypt` und beobachte den Klartextversuch.
4. **Ausgehend erzwingen:** Lasse Postfix gegen einen Empfänger ohne TLS senden.
5. **Laufzeit und TLSA:** Prüfe Ablauf und erzeuge einen TLSA-Eintrag.

Die ausgearbeitete Übung mit Schritten steht in `07-tls-und-zertifikate/07.1-tls-und-zertifikate.md`.

#### Kontrollfragen
1. Was ist der Unterschied zwischen `may` und `encrypt`?
2. Warum schützt opportunistisches TLS nicht vor einem aktiven Angreifer?
3. Was bewirkt `smtp_tls_security_level = encrypt` für ausgehende Post?
4. Wozu dient ein TLSA-Eintrag?

---

### Modul 8: Relay-Schutz und Missbrauch
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: offenes Relay erkennen und verhindern.
  * Nach Abschluss dieses Moduls kann der Lernende: standardprüfungen des Servers (HELO, Absender, Empfänger) einsetzen.
  * Nach Abschluss dieses Moduls kann der Lernende: ratenbegrenzungen für Clients konfigurieren.
  * Nach Abschluss dieses Moduls kann der Lernende: das eigene Labor mit einer Testreihe prüfen.
* **Voraussetzungen:** Modul 03 und 04.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 8.1 | Was ist ein offenes Relay? | 1 |
| 8.2 | `mynetworks` und Relay-Regeln | 1.5 |
| 8.3 | Testreihe | 1.5 |
| 8.4 | Ratenbegrenzung | 1 |
| 8.5 | HELO- und Protokollprüfung | 1 |
| 8.6 | Anmeldung am MSA (Überblick) | 1 |
| 8.7 | Missbrauch erkennen | 1 |
| 8.8 | Fehlersuche: Blocklisteneintrag | 0.5 |

*Summe der Einheiten: 8.5 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Labor mit fremder Sicht:** Setze `mynetworks` so, dass der Testclient als fremd gilt.
2. **Relay-Testreihe:** Prüfe fünf Fälle gegen den eigenen Server.
3. **Eigenes Netz erlauben:** Erlaube `127.0.0.0/8` und wiederhole.
4. **Ratenbegrenzung:** Begrenze Nachrichten je Client.
5. **HELO verlangen:** Verlange `EHLO` vor `MAIL FROM`.

Die ausgearbeitete Übung mit Schritten steht in `08-relay-schutz-und-missbrauch/08.1-relay-schutz-und-missbrauch.md`.

#### Kontrollfragen
1. Wann ist ein Server ein offenes Relay?
2. Was bewirkt `reject_unauth_destination`?
3. Wie wirkt `smtpd_client_message_rate_limit`?
4. Wozu verlangt man `EHLO`?

---

### Modul 9: DLP und Compliance
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: vertrauliche Inhalte (Kartennummer, IBAN, Kennzeichnung) mit einem Skript erkennen.
  * Nach Abschluss dieses Moduls kann der Lernende: verdächtige Nachrichten mit Postfix anhalten und freigeben.
  * Nach Abschluss dieses Moduls kann der Lernende: eine Archivkopie aller Post (`always_bcc`) einrichten und durchsuchen.
  * Nach Abschluss dieses Moduls kann der Lernende: aufbewahrungsfristen modellieren.
* **Voraussetzungen:** Modul 05.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 9.1 | Datenabfluss und Schutzziele | 1 |
| 9.2 | Erkennungsmerkmale | 1.5 |
| 9.3 | Aktionen: warnen, halten, ablehnen | 1 |
| 9.4 | Archivierung | 1.5 |
| 9.5 | Aufbewahrung und Löschkonzept | 1 |
| 9.6 | Datenschutz und Mitbestimmung | 1 |
| 9.7 | Cloud-Dienste (nur Überblick) | 1 |
| 9.8 | Fehlersuche: Fehlalarme | 0.5 |

*Summe der Einheiten: 8.5 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Labor mit Archiv:** Lege ein Archivpostfach an und halte Nachrichten mit „VERTRAULICH“ an.
2. **Archivkopie prüfen:** Sende eine normale Nachricht.
3. **Halten und freigeben:** Beobachte eine angehaltene Nachricht.
4. **Muster erkennen:** Prüfe Beispieltexte auf IBAN, Kartennummer und Kennzeichnung.
5. **Archiv durchsuchen und Fristen:** Suche im Archiv und berechne Löschtermine.

Die ausgearbeitete Übung mit Schritten steht in `09-dlp-und-compliance/09.1-dlp-und-compliance.md`.

#### Kontrollfragen
1. Warum nutzt man bei Kartennummern eine Prüfsumme?
2. Was bewirkt `always_bcc`?
3. Warum ist ein Vier-Augen-Prinzip bei `HOLD` sinnvoll?
4. Welche rechtlichen Fragen stellt ein Mailarchiv?

---

### Modul 10: Spamfilter, Reputation und Zustellbarkeit
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: einfache Protokollprüfungen (HELO, Absenderformat) einsetzen.
  * Nach Abschluss dieses Moduls kann der Lernende: das Prinzip einer DNS-Blockliste nachvollziehen.
  * Nach Abschluss dieses Moduls kann der Lernende: ein einfaches Bewertungsmodell mit Trefferquote und Fehlalarmen auswerten.
  * Nach Abschluss dieses Moduls kann der Lernende: die Zustellbarkeit einer Domäne anhand der DNS-Einträge prüfen.
* **Voraussetzungen:** Modul 02, 06 und 08.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 10.1 | Ebenen der Spamabwehr | 1 |
| 10.2 | Protokollprüfungen | 1 |
| 10.3 | Blocklisten | 1.5 |
| 10.4 | Inhaltsbewertung | 1.5 |
| 10.5 | Authentifizierung und Reputation | 1 |
| 10.6 | Zustellbarkeit prüfen | 1 |
| 10.7 | Aufwärmen und Bounce-Raten | 1 |
| 10.8 | Fehlersuche: Post landet im Spam | 0.5 |

*Summe der Einheiten: 8.5 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Protokollprüfungen:** Lehne ungültiges `HELO` und Absender ab.
2. **Blockliste:** Baue eine kleine Blockliste im Labor und frage sie ab.
3. **Bewertungsmodell:** Bewerte acht erfundene Nachrichten.
4. **Zustellbarkeitsprüfung:** Prüfe die Testdomäne.
5. **Aufwärmplan:** Rechne einen Plan.

Die ausgearbeitete Übung mit Schritten steht in `10-spamfilter-reputation-und-zustellbarkeit/10.1-spamfilter-reputation-und-zustellbarkeit.md`.

#### Kontrollfragen
1. Wie funktioniert eine DNSBL-Abfrage?
2. Was ist ein Fehlalarm?
3. Warum steigert man das Sendevolumen langsam?
4. Welche DNS-Einträge sind für die Zustellbarkeit wichtig?

---

### Modul 11: Monitoring, Mailflow, Incident Response und Forensik
* **Priorität:** 1
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: das Mail-Log nach Zustellstatus und Gegenstellen auswerten.
  * Nach Abschluss dieses Moduls kann der Lernende: die Warteschlange mit Schwellenwerten überwachen.
  * Nach Abschluss dieses Moduls kann der Lernende: einen Missbrauchsfall erkennen und mit Warteschlangenbefehlen eindämmen.
  * Nach Abschluss dieses Moduls kann der Lernende: kopfzeilen forensisch lesen und Beweise sichern.
* **Voraussetzungen:** Modul 03, 08 und 09.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 11.1 | Kennzahlen des Mailflows | 1 |
| 11.2 | Log auswerten | 1.5 |
| 11.3 | Warteschlange überwachen | 1 |
| 11.4 | Missbrauch erkennen | 1 |
| 11.5 | Eindämmen und bereinigen | 1.5 |
| 11.6 | Forensik der Kopfzeilen | 1 |
| 11.7 | Beweissicherung und Wiederherstellung | 1 |
| 11.8 | Nachbereitung | 0.75 |

*Summe der Einheiten: 8.75 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Verkehr erzeugen:** Erzeuge Post mit Erfolg, Ablehnung und Rückstellung.
2. **Log auswerten:** Zähle Status und Gegenstellen.
3. **Warteschlange überwachen:** Schreibe eine Prüfung mit Rückgabewerten.
4. **Missbrauch eindämmen:** Erkenne und stoppe einen Massenversand.
5. **Forensik und Wiederherstellung:** Analysiere eine Nachricht und stelle Post aus der Sicherung wieder her.

Die ausgearbeitete Übung mit Schritten steht in `11-monitoring-mailflow-incident-response-und-forensik/11.1-monitoring-mailflow-incident-response-und-forensik.md`.

#### Kontrollfragen
1. Was bedeutet `deferred`, was `bounced`?
2. Wie erkennt man ein kompromittiertes Konto im Log?
3. Warum zuerst anhalten und dann löschen?
4. Warum sind `Received`-Zeilen vor dem eigenen Server nur bedingt glaubwürdig?

---

### Modul 12: Automation, Governance, Migration, Kosten, Resilienz und Roadmap
* **Priorität:** 2
* **Zeitaufwand:** 9 UE
* **Überprüfbare Lernziele:**
  * Nach Abschluss dieses Moduls kann der Lernende: die Konfiguration versionieren und Änderungen prüfen und zurückrollen.
  * Nach Abschluss dieses Moduls kann der Lernende: eine Pilotmigration über Transportregeln durchführen und zurücknehmen.
  * Nach Abschluss dieses Moduls kann der Lernende: kosten und Wiederherstellungsziele modellieren.
  * Nach Abschluss dieses Moduls kann der Lernende: verantwortlichkeiten und Roadmap festhalten.
* **Voraussetzungen:** Modul 01 bis 11.

#### Tabelle „Lerneinheiten laut Lehrplan“
| Einheit | Inhalt | Stunden (UE) |
| :--- | :--- | :--- |
| 12.1 | Konfiguration als Code | 1.5 |
| 12.2 | Einspielen und Zurückrollen | 1 |
| 12.3 | Pilotmigration | 1.5 |
| 12.4 | Kosten und Betriebsmodelle | 1 |
| 12.5 | Resilienz: Sicherung, Sekundär-MX | 1 |
| 12.6 | Governance und Verantwortung | 1 |
| 12.7 | Lieferanten und Verträge | 1 |
| 12.8 | Roadmap | 0.75 |

*Summe der Einheiten: 8.75 UE.*

#### Praxisaufgaben (Hands-on Lab)

1. **Konfiguration versionieren:** Lege ein Git-Repository an und sieh Änderungen.
2. **Einspielen mit Rückrollen:** Spiele eine gute und eine fehlerhafte Änderung ein.
3. **Pilotmigration:** Leite ein Postfach auf das „neue System“.
4. **Kosten und Ziele:** Rechne ein Modell.
5. **RACI und Roadmap:** Lege beide Dokumente an.

Die ausgearbeitete Übung mit Schritten steht in `12-automation-governance-migration-und-roadmap/12.1-automation-governance-migration-und-roadmap.md`.

#### Kontrollfragen
1. Warum prüft man vor dem Einspielen und rollt bei Fehlern zurück?
2. Wozu dient ein Pilotbetrieb?
3. Warum die TTL vor einer MX-Änderung senken?
4. Wer ist für Archiv und Aufbewahrung verantwortlich?

---
