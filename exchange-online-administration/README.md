# Exchange Online Administration (P37)

Übungsreihe zur Administration von Exchange Online in einem Test-Tenant: Überblick und Grenzwerte, Postfachtypen, Empfänger und Verteilerlisten, Mailfluss und Connectoren, Transportregeln, Schutz vor Spam und Schadsoftware, Aufbewahrung, Migration und Hybrid, PowerShell-Verwaltung sowie Nachrichtenverfolgung und Fehlersuche. 10 Module, 110 Unterrichtseinheiten zu 45 Minuten, davon 1 Modul mit Priorität 2 (Vertiefung). Die Aufgabentexte und Kontrollfragen stammen aus dem Lehrplan P37 (Reihe „Lehrplan-Prompts“, Datei `P37-exchange-online-administration.md`) und sind unverändert; Hinweise, Musterlösungen und Ergänzungen sind Teil der Ausarbeitung und gekennzeichnet.

> **Prüfstand, ehrlich:** **Nur als Python-Modelle im Cloud-Container ausgeführt; weder ein Microsoft-365-Tenant noch PowerShell wurden verwendet.** Alle Skripte der Module 1 bis 10 liefen mit Python 3; die Ausgaben stehen in den Ordnern `beispiele/`. Alle Daten sind erfunden. Portalmenüs, Cmdlets und Standardwerte sind nicht bestätigt, ausgenommen die in Modul 1 genannten Grenzwerte (Microsoft Learn, Abruf 20.11.2026). Offene Punkte: [`befehle-nicht-bestaetigt.md`](befehle-nicht-bestaetigt.md); Anmerkungen zum Lehrplan: [`lehrplan-korrekturen.md`](lehrplan-korrekturen.md).

## Umgebung

Ein **Microsoft-365-Test-Tenant** (kein produktiver Tenant); Laufzeit und mögliche Kosten vorab prüfen. Arbeitsplatz: Windows 11 mit Browser und PowerShell. Die Python-Skripte brauchen nur `python3` und laufen ohne Verbindung zum Tenant.

## Module

| Nr. | Modul | Zeit | Prüfstand |
|---|---|---|---|
| 01 | [Überblick, Lizenzen und Grenzwerte](01-ueberblick-und-grenzwerte/) | 7,5 h | Skript im Container ausgeführt; Tenant nicht verwendet. |
| 02 | [Postfachtypen und Massenanlage](02-postfachtypen-und-massenanlage/) | 7,5 h | Skript im Container ausgeführt; Lizenzangaben nicht bestätigt. |
| 03 | [Empfänger, Gruppen und Verteilerlisten](03-empfaenger-und-verteilerlisten/) | 9 h | Skript im Container ausgeführt; Gruppen erfunden. |
| 04 | [Mailfluss, akzeptierte Domains und Connectoren](04-mailfluss-und-connectoren/) | 9 h | Skript im Container ausgeführt; Modell vereinfacht. |
| 05 | [Transportregeln (Mailflussregeln)](05-transportregeln/) | 9 h | Skript im Container ausgeführt; Modell. |
| 06 | [Schutz vor Spam und Schadsoftware (Exchange Online Protection)](06-schutz-vor-spam-und-schadsoftware/) | 9 h | Skript im Container ausgeführt; Modell, nicht die echte Bewertung. |
| 07 | [Aufbewahrung und Compliance im Überblick](07-aufbewahrung-und-compliance/) | 7,5 h | Skript im Container ausgeführt; Fristen erfunden. |
| 08 | [Migration und Hybrid im Überblick](08-migration-und-hybrid/) (Priorität 2) | 7,5 h | Skript im Container ausgeführt; Annahmen. |
| 09 | [Verwaltung mit PowerShell](09-verwaltung-mit-powershell/) | 9 h | Python-Prüfung ausgeführt; PowerShell nicht verwendet. |
| 10 | [Nachrichtenverfolgung und Fehlersuche](10-nachrichtenverfolgung-und-fehlersuche/) | 7,5 h | Skript im Container ausgeführt; Daten erfunden. |

Summe 82,5 Stunden.

## Weitere Dateien

- [werkzeuge-einrichten.md](werkzeuge-einrichten.md): Labor und Werkzeuge.
- [befehle-nicht-bestaetigt.md](befehle-nicht-bestaetigt.md) und [lehrplan-korrekturen.md](lehrplan-korrekturen.md).
- Seit dem 14.12.2026 hat jedes Modul „Hintergrund“ und „Schritt für Schritt“.

## Aufbau eines Moduls

Ordner `NN-kurzname/` mit `README.md`, der Übung `NN.1-….md` (Lernziele, Voraussetzungen, Grundbegriffe, Aufgaben, Hinweise, Kontrollfragen, einklappbare Musterlösung, Erweiterungen, Quellen), den Skripten und Beispieldaten des Moduls und einem Ordner `beispiele/` mit den echten Ausgaben der Läufe. Die Skripte der Module liegen im jeweiligen Modulordner.

## Hinweise

- Die Skripte sind reine Python-Modelle und ändern nichts am System; sie greifen nicht auf Exchange Online zu.
- Es werden nur die reservierten Beispiel-Domains `example.com`, `example.net`, `example.org` und Dokumentationsadressen verwendet.
- Im Test-Tenant nur Testkonten verwenden; keine echten Kennwörter in Skripte schreiben.
- Die `.ps1`-Beispiele in Modul 9 wurden nicht ausgeführt; vor jedem Lauf mit `-WhatIf` prüfen.

## Lizenz

- Skripte: MIT, siehe [`LICENSE`](LICENSE)
- Texte: CC BY 4.0, siehe [`LICENSE-DOCS.md`](LICENSE-DOCS.md)

*Lizenz: Text CC BY 4.0, Skripte MIT, siehe `LICENSE-DOCS.md` und `LICENSE` im Kursordner. Alle Personen, Firmen, Zahlen und Termine sind frei erfunden. Windows und Windows Server sind Marken der Microsoft Corporation; dieses Dokument steht in keiner Verbindung zu Microsoft.*
