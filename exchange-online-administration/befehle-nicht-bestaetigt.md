# Befehle und Aussagen, die nicht bestätigt sind

Prüfliste für den ersten Durchlauf in den Hyper-V-VMs: Befund und Datum eintragen, danach den Hinweis in der Übung entfernen. Legende: **Q** = gegen Quelle gelesen; **L** = im Labor (Container) ausgeführt; **–** = weder noch.

| Modul | Befehl oder Aussage | Status | Nächster Schritt |
|---|---|---|---|
| alle | Test-Tenant (Developer-Programm oder E3-Testversion), Administrator-Testkonto | – | Tenant beschaffen; Laufzeit und Kosten vorab prüfen |
| 01 | `limits.py` (Grenzwerte aus Microsoft Learn, Abruf 20.11.2026), Base64-Gegenprobe mit `base64` | L (Python 3); Werte aus Dokumentation | Werte gegen aktuelle Seite prüfen |
| 02 | `postfach_csv.py` (CSV-Prüfung) | L (Python-Modell) | Lizenzbedarf je Typ in der Dokumentation prüfen |
| 03 | `verteiler_aufloesen.py` | L (Python-Modell, erfundene Gruppen) | Verhalten echter Gruppen im Tenant prüfen |
| 04 | `mailfluss.py` | L (vereinfachtes Entscheidungsmodell) | Connectoren und akzeptierte Domains im Tenant anlegen und testen |
| 05 | `transportregeln.py`; `New-TransportRule` und Portal | L (Modell); PowerShell/Portal – | Regeln im Tenant im Testmodus anlegen |
| 06 | `eop_modell.py`; Richtlinien im Portal | L (Modell); Portal – | Richtlinien und Quarantäne im Tenant ansehen |
| 07 | `aufbewahrung.py`; Aufbewahrungsrichtlinien im Portal | L (Modell, erfundene Fristen); Portal – | Standardfristen und Hold im Tenant prüfen |
| 08 | `migration_planer.py` | L (Modell, Annahmen) | Migrationsarten in der Dokumentation prüfen |
| 09 | `cmdlet_check.py`, `.ps1`-Beispiele; `Connect-ExchangeOnline`, `Get-Mailbox`, `-WhatIf` | L (Textprüfung); PowerShell – | Befehle in PowerShell mit Test-Tenant ausführen |
| 10 | `nachrichtenverfolgung.py` (erfundene CSV); `Get-MessageTrace` | L (Modell); PowerShell – | Verfolgung im Tenant mit echtem Export prüfen |
