# Werkzeuge einrichten (E-Mail-Routing, SMTP und Mail Security)

*Erstellt am 18.12.2026. Die Übungen wurden im Cloud-Container ausgeführt (Ubuntu 24.04, Postfix 3.8.6, BIND 9.18, OpenSSL 3.0, Python 3.13).*

## Was du brauchst

| Was | Wofür |
|---|---|
| Linux (Ubuntu 24.04 in VM oder WSL) | alle Übungen |
| `postfix` | eigene Instanz je Übung |
| `swaks` | Test-Mails und SMTP-Dialoge |
| `bind9`, `bind9-utils`, `bind9-dnsutils` | Testzonen (Module 02, 06, 10) |
| `opendkim-tools` | DKIM-Schlüssel (Modul 06) |
| `openssl` | Zertifikate (Modul 07) |
| Python 3 mit `dnspython`, `dkimpy`, `pyspf` | Auswertungen (ab Modul 02) |
| `git` | Modul 12 |
| Administratorrechte | Postfix-Instanz, Port 2525 |

Installation unter Ubuntu: `sudo apt install postfix swaks bind9 bind9-utils bind9-dnsutils opendkim-tools openssl python3-dnspython python3-dkim python3-spf git` (bei der Postfix-Installation „Keine Konfiguration“ wählen; ein Systempostfix wird nicht gebraucht). Die Übungen starten mit `postfix -c <Ordner>/etc` eine **eigene Instanz** mit Port 2525 und beenden sie am Ende; ein vorhandener Dienst auf Port 25 bleibt unberührt, `pkill named` beendet aber alle `named`-Prozesse.

## Regeln

Alle Daten sind erfunden; nur Loopback-Adressen. Relay-, Missbrauchs- und Phishing-Tests nur gegen den eigenen Laborserver. Wegwerf-Schlüssel nie weitergeben.

## Aufräumen

Jede Übung stoppt ihre Postfix-Instanz und löscht ihren Ordner `/tmp/ml-NN`.
