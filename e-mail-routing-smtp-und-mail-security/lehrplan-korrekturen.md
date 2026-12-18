# Anmerkungen zum Lehrplan E-Mail-Routing, SMTP & Mail Security

Beim Ausarbeiten aufgefallene Punkte zur Excel-Vorlage „Lehrplan - E-Mail-Routing, SMTP & Mail Security.xlsx“. Die Vorlage hat **15 Module**; die Ausarbeitung verdichtet sie auf **zwölf Module zu je neun Unterrichtseinheiten (108 UE)**, damit sie zu den übrigen Kursen passt.

| Nr. | Modul | Befund | Vorschlag |
|---|---|---|---|
| 1 | alle | **Umfang:** 15 Module der Vorlage auf 12 verdichtet. Zuordnung: Modul 4+5 der Vorlage → Modul 04 (Routing, Transportregeln, Adressen); Modul 6 → 05; 7 → 06; 8 → 07; 9 → 08; 10 → 09; 11 → 10; 12+13 → 11 (Monitoring, Incident Response, Forensik); 14+15 → 12 (Automation, Governance, Migration, Kosten, Roadmap). Modul 1 bis 3 unverändert. | Zuordnung in `lehrplan.md` vermerkt. |
| 2 | alle | **Prioritäten:** Alle Module der Vorlage haben Priorität 1, außer den ursprünglichen Modulen 14 und 15 (Priorität 2); das verdichtete Modul 12 übernimmt Priorität 2. | übernommen. |
| 3 | 04 | **Exchange-Begriffe:** Die Vorlage verwendet Begriffe aus Exchange (Transportregeln, Connectoren). Ausgeführt wurde nur Postfix; die Entsprechungen sind beschrieben. | Entsprechung im Text; Exchange nicht ausgeführt. |
| 4 | 05 | **Anti-Phishing und Anhangsschutz:** Die Vorlage nennt Verfahren wie URL-Umschreibung und Sandboxing, die ohne Produkt nicht nachzubauen sind. | Nur Regeln, Skripte und Grenzen geübt. |
| 5 | 10 | **Spamfilter und Reputation:** Ein lernender Filter und echte Blocklisten waren im Labor nicht verfügbar; ein Bewertungsmodell und eine lokale Blockliste ersetzen sie. | als Modell gekennzeichnet. |
| 6 | 06 | **Überschneidung:** Die Repositories enthalten bereits Kurse zu SPF/DKIM/DMARC und zu Postfix/Dovecot; dieser Kurs deckt dasselbe Thema aus Sicht des Mail-Routings und der Sicherheit ab. | Überschneidungen bewusst belassen; bei Pflege abgleichen. |
| 7 | alle | **Fachliche Durchsicht:** Die Texte wurden nicht von einer Fachperson durchgesehen; RFC 5321, 7208, 6376, 7489 und das Postfix-Handbuch wurden nicht gelesen. | Durchsicht durch eine Fachperson. |
