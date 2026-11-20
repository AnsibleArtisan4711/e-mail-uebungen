# 09 Spam

Übung **09.1** (Priorität 2, Vertiefung, kann bei Zeitmangel entfallen). Geschätzte Zeit: 6 bis 8 Stunden (Schätzung; Lehrplan: 10 UE zu 45 Minuten = 7,5 Stunden).

> Skript im Container ausgeführt; externe Filter nicht ausgeführt.

| Datei | Zweck |
|---|---|
| `09.1-spam-und-missbrauchsschutz.md` | Die Übung mit Aufgaben, Kontrollfragen und Musterlösung |
| `spam_regeln.sh` | Spam- und Missbrauchsschutz auf Postfix-Ebene: HELO-Pflicht, Absender-Prüfung, header_checks, Rate-Limit. (SpamAssassin/ClamAV/Rspamd werden hier NICHT ausgeführt.) |
| `beispiele/spam_regeln.ausgabe.txt` | Echte Ausgabe des Laufs von `spam_regeln` |
