# 03 SPF

Übung **03.1** (Priorität 1). Geschätzte Zeit: 7 bis 9 Stunden (Schätzung; Lehrplan: 12 UE zu 45 Minuten = 9 Stunden).

> Skript im Container ausgeführt; `temperror` nicht ausgelöst.

| Datei | Zweck |
|---|---|
| `03.1-spf-grundlagen.md` | Die Übung mit Aufgaben, Kontrollfragen und Musterlösung |
| `spf.sh` | SPF: Einträge anlegen, Ergebnisse (pass, fail, softfail, neutral, none, permerror) mit pyspf prüfen |
| `spf_pruefen.py` | SPF-Prüfung mit pyspf gegen den Test-DNS-Server. Jede Zeile: Absender-IP, Absenderadresse (MAIL FROM), HELO-Name, Erwartung. |
| `beispiele/spf.ausgabe.txt` | Echte Ausgabe des Laufs von `spf` |
