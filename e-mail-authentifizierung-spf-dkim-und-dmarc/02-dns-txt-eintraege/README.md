# 02 DNS-TXT

Übung **02.1** (Priorität 1). Geschätzte Zeit: 5 bis 6 Stunden (Schätzung; Lehrplan: 8 UE zu 45 Minuten = 6 Stunden).

> Skript im Container ausgeführt.

| Datei | Zweck |
|---|---|
| `02.1-dns-txt-eintraege.md` | Die Übung mit Aufgaben, Kontrollfragen und Musterlösung |
| `dns_txt.sh` | TXT-Einträge für E-Mail: kurzer SPF-Eintrag, langer DKIM-Schlüssel (geteilt in Abschnitte), Abfrage mit dig und Python |
| `txt_split.py` | TXT-Einträge: ein einzelner Zeichenkettenabschnitt ist auf 255 Zeichen begrenzt; längere Werte (z. B. DKIM-Schlüssel) werden in |
| `beispiele/dns_txt.ausgabe.txt` | Echte Ausgabe des Laufs von `dns_txt` |
