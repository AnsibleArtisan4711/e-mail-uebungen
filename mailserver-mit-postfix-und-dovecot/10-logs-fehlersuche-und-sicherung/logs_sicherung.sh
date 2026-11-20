#!/usr/bin/env bash
# Abschlussrunde: Betrieb simulieren, Protokoll auswerten, Postfächer und Konfiguration sichern und die Wiederherstellung prüfen
. "$(dirname "$0")/../lab.sh"
H="$(cd "$(dirname "$0")" && pwd)"
lab_up
swa() { swaks --server 127.0.0.1:5587 --tls --auth PLAIN --auth-user t39alice --auth-password pw-alice --from t39alice@example.com --to "$1" --h-Subject "$2" >/dev/null 2>&1; }
step "1. Betrieb simulieren: zugestellt, nicht erreichbar, abgelehnt"
smtp_roh anna@example.net t39alice@example.com "Rechnung" >/dev/null; smtp_roh anna@example.net t39bob@example.com "Termin" >/dev/null; smtp_roh anna@example.net t39bob@example.com "Zweiter Termin" >/dev/null
swa extern@example.net "an externen Server"; smtp_roh anna@example.net fremd@example.org "Relay" >/dev/null; smtp_roh anna@example.net unbekannt@example.com "Tippfehler" >/dev/null; sleep 4
echo "Zeilen im Protokoll: $(wc -l < $W/maillog)"
step "2. Auswertung mit log_auswerten.py"
python3 $H/log_auswerten.py $W/maillog
step "3. Sicherung: Postfächer, Postfix-Konfiguration, Dovecot-Konfiguration (ohne Warteschlange)"
mkdir -p $W/backup; tar czf $W/backup/mail.tar.gz -C / home/t39alice/Maildir home/t39bob/Maildir tmp/p39/pf tmp/p39/dovecot.conf tmp/p39/users 2>/dev/null
ls -l $W/backup/mail.tar.gz | awk '{print "Archiv: " ($5>0?"vorhanden":"leer")}'
tar tzf $W/backup/mail.tar.gz | grep -E 'Maildir/(new|cur)/.' | grep -vc '/$' | sed 's/^/Nachrichtendateien im Archiv: /'
step "4. Wiederherstellung in ein anderes Verzeichnis und Vergleich der Prüfsummen"
mkdir -p $W/restore && tar xzf $W/backup/mail.tar.gz -C $W/restore
( cd /home/t39bob/Maildir && find new cur -type f -exec sha256sum {} \; | awk '{print $1}' | sort ) > $W/s1
( cd $W/restore/home/t39bob/Maildir && find new cur -type f -exec sha256sum {} \; | awk '{print $1}' | sort ) > $W/s2
cmp $W/s1 $W/s2 && echo "Prüfsummen der $(wc -l < $W/s1) Nachrichten von t39bob stimmen überein"
step "5. Einzelne Nachricht zurückholen (Benutzer hat sie gelöscht)"
f=$(ls /home/t39bob/Maildir/new | head -1); rm /home/t39bob/Maildir/new/$f
echo "nach dem Löschen: $(ls /home/t39bob/Maildir/new | wc -l) Nachricht(en)"
cp $W/restore/home/t39bob/Maildir/new/$f /home/t39bob/Maildir/new/$f; chown t39bob:t39bob /home/t39bob/Maildir/new/$f
imap_roh t39bob pw-bob 'SELECT INBOX' | grep -E 'EXISTS'
lab_down
