#!/usr/bin/env bash
# SMTP-Dialog von Hand: der Weg einer Nachricht vom MUA über den MTA (Postfix) und den MDA (local) ins Postfach, danach per IMAP gelesen
. "$(dirname "$0")/../lab.sh"
lab_up
step "1. SMTP-Dialog an Port 2525 (MUA spielt der Client mit nc)"
smtp_roh anna@example.net t39alice@example.com "Erste Testnachricht"
sleep 2
step "2. Zustellung im Protokoll (MTA -> MDA)"
grep -E 'smtpd|cleanup|qmgr|local' $W/maillog | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //' | grep -v 'warning: dict_nis'
step "3. Die Nachricht liegt als Datei im Maildir (new/)"
ls /home/t39alice/Maildir/new
step "4. Kopfzeilen: Received-Zeile zeigt den Weg"
sed -n '1,/^$/p' /home/t39alice/Maildir/new/* | sed -E 's/id [0-9A-F]+/id <ID>/'
step "5. Abruf per IMAP (MUA liest, Dovecot liefert)"
imap_roh t39alice pw-alice 'SELECT INBOX' 'FETCH 1 (BODY[HEADER.FIELDS (FROM SUBJECT)])' | grep -vE 'CAPABILITY|PERMANENTFLAGS|UIDVALIDITY|Select completed|UIDNEXT'
lab_down
