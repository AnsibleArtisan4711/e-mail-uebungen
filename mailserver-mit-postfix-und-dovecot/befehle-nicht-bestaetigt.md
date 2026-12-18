# Befehle und Aussagen, die nicht bestätigt sind

Prüfliste für den ersten Durchlauf in den Hyper-V-VMs: Befund und Datum eintragen, danach den Hinweis in der Übung entfernen. Legende: **Q** = gegen Quelle gelesen; **L** = im Labor (Container) ausgeführt; **–** = weder noch.

| Modul | Befehl oder Aussage | Status | Nächster Schritt |
|---|---|---|---|
| alle | Aufbau des Hyper-V-Labors (privater Switch `Lab-Mail`, `dns01`, `mail01`, `win11`) | – | laut Lehrplan aufbauen und prüfen |
| 01 | `lab.sh` mit privatem Postfix, Dovecot und dnsmasq; `smtp_dialog.sh` (SMTP-Dialog mit `nc`, `swaks`) | L (Postfix 3.8.6, Dovecot 2.3.21) | auf `mail01` mit den Standardports und `systemd` wiederholen |
| 02 | `postconf -n`, `-d`, `-e`, `-X`, `-M`, `postfix check`, `postfix reload` | L | auf `mail01` ohne `-c` wiederholen |
| 03 | `dig MX/A/TXT`, `mx_auswahl.py` (dnspython); BIND-Zonendatei | L (dnsmasq); BIND – | Zone auf `dns01` anlegen und prüfen |
| 04 | `postalias`, `postmap`, `aliases`, `virtual_alias_maps`, `local_recipient_maps` | L | auf `mail01` mit `/etc/aliases` wiederholen |
| 05 | IMAP von Hand, `doveadm mailbox`, `doveadm search`; Thunderbird auf `win11` | L; Thunderbird – | auf `win11` einrichten; Menüs eintragen |
| 06 | `openssl s_client -starttls smtp/imap`, `smtpd_tls_security_level=encrypt`, `smtpd_tls_loglevel` | L (selbst signiertes Zertifikat) | mit Zertifikat einer Zertifizierungsstelle prüfen |
| 07 | Submission mit SASL über Dovecot, `swaks --tls --auth PLAIN` | L | auf `mail01` mit Port 587 wiederholen |
| 08 | `mynetworks`, Relay-Test, `postqueue -p/-j/-f`, `postcat -q`, `postsuper -d` | L | Ablaufzeit (`maximal_queue_lifetime`) prüfen |
| 09 | `header_checks`, `smtpd_helo_restrictions`, `smtpd_sender_restrictions`, Rate-Limit; SpamAssassin/Rspamd/ClamAV/`postscreen` | L (Postfix-Regeln); Filter – (nicht ausgeführt) | Filter optional einrichten und testen |
| 10 | `log_auswerten.py`, `tar`-Sicherung, Wiederherstellung mit Prüfsummen | L | mit echtem `/var/log/mail.log` testen |

**Nachtrag 18.12.2026:** Alle zehn Skripte der Reihe (`run_all.sh`) wurden im Cloud-Container (Ubuntu 24.04, Postfix 3.8.6, Dovecot 2.3.21, dnsmasq, swaks, Python 3.13) erneut ausgeführt. Die Ausgaben stimmten mit `beispiele/` überein; abweichend waren nur zufällige Werte (Queue-IDs, Zeiten, Reihenfolge zweier Warteschlangeneinträge).

Nicht ausgeführt: Hyper-V-VMs, Thunderbird auf `win11`, BIND, SpamAssassin/Rspamd/ClamAV, Zertifikate einer Zertifizierungsstelle, `doveconf -n`, `postscreen`, Menünamen der GUI-Schritte.
