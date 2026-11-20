#!/usr/bin/env python3
"""Migrationsplanung: Datenmenge, Dauer und Wellen berechnen. Alle Werte sind Annahmen (erfunden): Bandbreite 100 Mbit/s, nutzbarer Anteil 50 %."""
POSTFAECHER = [('Verwaltung', 12, 8), ('Vertrieb', 25, 15), ('Technik', 18, 30), ('Geschäftsführung', 4, 45), ('Archiv/Shared', 6, 60)]  # Gruppe, Anzahl, GB je Postfach
MBIT, ANTEIL = 100, 0.5
gb_h = MBIT / 8 * 3600 * ANTEIL / 1024          # GB je Stunde
print('Nutzbare Rate: %.1f GB/Stunde (%d Mbit/s x %d %%)' % (gb_h, MBIT, ANTEIL * 100))
print('%-18s %-8s %-10s %-10s %s' % ('Gruppe', 'Anzahl', 'Gesamt GB', 'Stunden', 'Nächte (8 h/Nacht)'))
tg = th = 0
for g, n, gb in POSTFAECHER:
    ges = n * gb; h = ges / gb_h; tg += ges; th += h
    print('%-18s %-8d %-10d %-10.1f %.1f' % (g, n, ges, h, h / 8))
print('%-18s %-8d %-10d %-10.1f %.1f' % ('gesamt', sum(p[1] for p in POSTFAECHER), tg, th, th / 8))
print('\nBei zwei parallelen Migrationsströmen (Annahme, Bandbreite nicht der Engpass): %.1f Stunden' % (th / 2))
