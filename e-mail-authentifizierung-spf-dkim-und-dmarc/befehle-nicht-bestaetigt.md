# Befehle und Aussagen, die nicht bestätigt sind

Prüfliste für den ersten Durchlauf in den Hyper-V-VMs: Befund und Datum eintragen, danach den Hinweis in der Übung entfernen. Legende: **Q** = gegen Quelle gelesen; **L** = im Labor (Container) ausgeführt; **–** = weder noch.

| Modul | Befehl oder Aussage | Status | Nächster Schritt |
|---|---|---|---|
| alle | Aufbau des Hyper-V-Labors (privater Switch `Lab-Auth`, `dns01`, `mail01`) | – | laut Lehrplan aufbauen und prüfen |
| 01 | `lab.sh` mit privatem dnsmasq und Postfix; `swaks --from … --h-From …` (gefälschte Nachricht) | L (Postfix 3.8.6) | auf `mail01` mit Standardports wiederholen |
| 02 | TXT-Einträge, `txt_split.py`, `dig TXT`, Python mit dnspython | L (dnsmasq); BIND – | Zone auf `dns01` anlegen |
| 03 | `spf_pruefen.py` mit pyspf 2.0.14 (pass, fail, softfail, neutral, none, permerror); `temperror` | L; `temperror` – (nicht ausgelöst) | Fehler bei DNS provozieren und prüfen |
| 04 | `spf_lookups.py` (Zähler vereinfacht), Grenze von zehn Abfragen mit pyspf | L; Regel aus Fachwissen | Regel in RFC 7208 nachlesen |
| 05 | `opendkim-genkey -b 2048`, Signieren und Prüfen mit dkimpy 1.1.8; Einrichtung auf Exchange Online | L; Exchange Online – (nicht bestätigt) | Portal/PowerShell-Schritte in einem Test-Tenant prüfen |
| 06 | `dkim_tags.py`, Schlüsselwechsel mit Überlappung (`dkim_rotation.sh`) | L | Wechselrhythmus mit dem Betrieb festlegen |
| 07 | `dmarc_pruefen.py` mit `mailauth.py` (Organisationsdomain vereinfacht, `pct` nicht berücksichtigt) | L; Public Suffix List – | mit Public Suffix List nachrüsten |
| 08 | `dmarc_bericht.py` mit erfundenem Bericht; Berichtsformat | L; Format nicht am Standard geprüft | mit einem echten Bericht testen |
| 09 | `einfuehrung.py` (erfundene Mengen und Quellen) | L; Daten erfunden | mit eigenen Berichtsdaten rechnen |
| 10 | `arc_header.py` (nur Aufbau, erfundene Signaturen); BIMI-Eintragsprüfung | L; Aussagen zu ARC/BIMI nicht bestätigt | Standards lesen; Signaturen mit echten Werkzeugen prüfen |
| 11 | `gesamt.sh` mit `senden.py` und `gesamtpruefung.py` | L | in Hyper-V mit zwei Servern (Absender/Empfänger) wiederholen |

**Nachtrag 18.12.2026:** Alle elf Skripte der Reihe (`run_all.sh`) wurden im Cloud-Container (Ubuntu 24.04, Postfix 3.8.6, dnsmasq, pyspf 2.0.14, dkimpy, `opendkim-genkey`, swaks, Python 3.13) erneut ausgeführt. Die Ausgaben stimmten mit `beispiele/` überein; abweichend waren nur zufällige Werte (Queue-IDs, Schlüsselteile, Signaturen).

Nicht ausgeführt: Hyper-V-VMs, BIND, Exchange Online (DKIM-Einrichtung über Portal und PowerShell), echte DMARC-Berichte, Kryptografie der ARC-Kette, `p=quarantine`/`reject` bei einem echten Empfänger, der Wert `temperror`, eigene SPF- und DMARC-Einträge der Schreibaufgaben (Modul 3 Aufgabe 2, Modul 7 Aufgabe 2).
