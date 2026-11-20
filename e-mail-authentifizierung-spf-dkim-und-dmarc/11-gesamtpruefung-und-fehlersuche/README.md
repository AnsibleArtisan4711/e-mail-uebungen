# 11 Gesamt

Übung **11.1** (Priorität 1). Geschätzte Zeit: 6 bis 8 Stunden (Schätzung; Lehrplan: 10 UE zu 45 Minuten = 7,5 Stunden).

> Skript im Container ausgeführt.

| Datei | Zweck |
|---|---|
| `11.1-gesamtpruefung-und-fehlersuche.md` | Die Übung mit Aufgaben, Kontrollfragen und Musterlösung |
| `gesamt.sh` | Gesamtprüfung: SPF, DKIM und DMARC im Zusammenspiel mit dem privaten Postfix (echte Zustellung, echte Prüfung der Maildir-Dateien) |
| `gesamtpruefung.py` | Prüft zugestellte Nachrichten wie ein empfangender Server: SPF, DKIM, DMARC, mit Ergebnis im Stil von Authentication-Results. |
| `senden.py` | Erzeugt drei Testnachrichten und liefert sie über SMTP an den privaten Postfix (127.0.0.1:2525) aus. |
| `beispiele/gesamt.ausgabe.txt` | Echte Ausgabe des Laufs von `gesamt` |
