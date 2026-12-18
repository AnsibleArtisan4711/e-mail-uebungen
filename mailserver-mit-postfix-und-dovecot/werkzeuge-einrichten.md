# Ausstattung für das Labor Mailserver mit Postfix und Dovecot

*Erstellt am 18.12.2026. Die Skripte wurden im Container mit privaten Instanzen geprüft, nicht in Hyper-V.*

## Was du brauchst

| Was | Wofür |
|---|---|
| ein Wegwerf-Linux-Rechner (Ubuntu 24.04 im Test), `root` | alle Labor-Module (Skripte legen Test-Konten an) |
| Pakete `postfix`, `dovecot-core`, `dovecot-imapd`, `dnsmasq`, `swaks`, `openssl`, `netcat-openbsd`, `dnsutils` | Module 1 bis 10 |
| Python 3 mit `dnspython` | Modul 3 (`mx_auswahl.py`), Modul 10 (Auswertung braucht nur Python 3) |
| freie Ports 2525, 5587, 1143 und 5353 auf `127.0.0.1` | private Instanzen |
| optional: Hyper-V-VMs `dns01`, `mail01`, `win11` | echtes Labor, im Kurs nicht aufgebaut |

## Vorbereiten

1. `sudo apt install postfix dovecot-core dovecot-imapd dnsmasq swaks openssl netcat-openbsd dnsutils python3-dnspython`. Die Dienste der Pakete sollen nicht dauerhaft laufen; die Skripte starten eigene Instanzen unter `/tmp/p39`.
2. Alle Skripte nacheinander: `sudo bash run_all.sh` im Kursordner. `lab_down` entfernt am Ende die Konten `t39alice` und `t39bob` sowie `/tmp/p39`.

## Testdaten

Domains, Adressen, die Konten `t39alice`/`t39bob` und ihre Passwörter sind erfunden und gelten nur im Labor.

## Aufräumen

Prüfe nach den Läufen: `id t39alice` (muss fehlen), `ls /tmp/p39` (muss fehlen), `pgrep -a dnsmasq` und `pgrep -a dovecot` (keine Instanz mit `/tmp/p39`).
