# Anmerkungen zum Lehrplan P39

Beim Ausarbeiten und Testen aufgefallene Punkte. Der Lehrplan selbst wurde zusammen mit der Übungsreihe erstellt und danach **nicht** verändert.

| Nr. | Modul | Befund | Vorschlag |
|---|---|---|---|
| 1 | alle | **Laborbeschreibung:** Der Prompt nennt „1x Mailserver-VM; 1x DNS-VM; 1x Windows-11-Client-VM“; die Skripte der Übung bilden das Labor mit privaten Instanzen auf lokalen Nicht-Standardports nach (kein `systemd`, kein BIND). | Im Lehrplan ist die Hyper-V-Variante beschrieben; die Skripte erstmals in Hyper-V ausführen. |
| 2 | 03 | **DNS-Server:** Der Test-DNS-Server ist `dnsmasq`; die Zonendatei für BIND ist nicht getestet. | BIND-Zone auf `dns01` anlegen und prüfen. |
| 3 | 08 | **Standardwert:** Der Standardwert von `maximal_queue_lifetime` wurde nicht geprüft und wird nicht genannt. | Mit `postconf -d maximal_queue_lifetime` ablesen. |
| 4 | 09 | **Priorität:** Modul 9 ist Priorität 2; kein anderes Modul setzt es voraus. Externe Filter wurden nicht ausgeführt. | Optional Rspamd oder SpamAssassin einrichten. |
| 5 | 03 | **CNAME-Aussage:** Die Aussage zu MX auf CNAME stammt aus Fachwissen; der RFC wurde nicht gelesen. | Gegen den RFC prüfen. |
| 6 | alle | **Quellen:** Weder die Dokumentation von Postfix und Dovecot noch die RFCs wurden gelesen. | Quellen lesen und eintragen. |
