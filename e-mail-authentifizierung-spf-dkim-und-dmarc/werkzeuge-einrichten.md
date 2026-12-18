# Ausstattung für das Labor SPF, DKIM und DMARC

*Erstellt am 18.12.2026. Die Skripte wurden im Container mit privaten Instanzen geprüft, nicht in Hyper-V.*

## Was du brauchst

| Was | Wofür |
|---|---|
| ein Wegwerf-Linux-Rechner (Ubuntu 24.04 im Test), `root` | alle Labor-Module (Skripte legen Test-Konten an) |
| Pakete `postfix`, `dnsmasq`, `swaks`, `opendkim-tools`, `dnsutils`, `netcat-openbsd`, `openssl`, `dovecot-core`, `dovecot-imapd` | Module 1 bis 7 und 11 |
| Python 3 mit `pyspf`, `dkimpy`, `dnspython` | Module 2 bis 11 |
| nur Python 3 | Module 8, 9, 10 (ohne Labor) |
| freie Ports 5353, 2525 und 5587 auf `127.0.0.1` | privates DNS und Postfix |
| optional: zwei Hyper-V-VMs `dns01`, `mail01` | echtes Labor, im Kurs nicht aufgebaut |

## Vorbereiten

1. Installiere die Pakete mit `sudo apt install postfix dnsmasq swaks opendkim-tools dnsutils netcat-openbsd openssl dovecot-core dovecot-imapd`. Die Dienste der Pakete sollen nicht dauerhaft laufen; die Skripte starten eigene Instanzen unter `/tmp/p38`.
2. Python-Pakete: `pip install pyspf dkimpy dnspython` (in einer venv oder mit `--break-system-packages`).
3. Alle Skripte nacheinander: `sudo bash run_all.sh` im Kursordner. `lab_down` entfernt am Ende die Konten `t38alice` und `t38bob` sowie `/tmp/p38`.

## Testdaten

Domains (`example.com`, `example.net`, `example.org`), Adressen, die Konten `t38alice` und `t38bob` und alle Schlüssel sind erfunden und gelten nur im Labor.

## Aufräumen

Prüfe nach den Läufen: `id t38alice` (muss fehlen), `ls /tmp/p38` (muss fehlen), `pgrep -a dnsmasq` (keine Instanz mit `/tmp/p38`).
