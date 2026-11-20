# Anmerkungen zum Lehrplan P38

Beim Ausarbeiten und Testen aufgefallene Punkte. Der Lehrplan selbst wurde zusammen mit der Übungsreihe erstellt und danach **nicht** verändert.

| Nr. | Modul | Befund | Vorschlag |
|---|---|---|---|
| 1 | alle | **Laborbeschreibung:** Der Prompt nennt „1x Linux-VM mit DNS; 1x Mailserver-VM“; die Skripte der Übung bilden das Labor mit privaten Instanzen auf lokalen Nicht-Standardports nach (kein `systemd`, kein BIND, nur ein Mailserver). Die Prüfung einer Nachricht von einer **fremden** IP ist daher nicht echt ausgeführt. | Im Lehrplan ist die Hyper-V-Variante beschrieben; Skripte erstmals in Hyper-V ausführen. |
| 2 | alle | **Quellen:** Weder die RFCs (7208, 6376, 7489, 8617) noch die Dokumentation von Postfix, OpenDKIM und Exchange Online wurden gelesen. | Quellen lesen und eintragen. |
| 3 | 04 | **Zähler:** Die Zählregel (zehn Mechanismen mit DNS-Abfrage) ist Fachwissen; der Zähler im Skript ist vereinfacht. | Gegen RFC 7208 prüfen. |
| 4 | 05 | **Doppelte From-Zeile in `h=`:** Die Bibliothek trägt `from` doppelt ein; die Erklärung (Mehrfachsignierung) ist nicht bestätigt. | In der Dokumentation von dkimpy nachlesen. |
| 5 | 07 | **Organisationsdomain:** Die Bestimmung ist vereinfacht (letzte zwei Namensteile). | Public Suffix List einbinden. |
| 6 | 08 | **Berichtsformat:** Der Aufbau des XML-Berichts stammt aus Fachwissen. | Gegen den Standard prüfen. |
| 7 | 10 | **Priorität:** Modul 10 ist Priorität 2; kein anderes Modul setzt es voraus. ARC-Signaturen werden nicht kryptografisch geprüft. | Optional mit einem ARC-Werkzeug ergänzen. |
