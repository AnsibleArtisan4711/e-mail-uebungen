#!/usr/bin/env bash
# Dovecot als IMAP-Server: Anmeldung, Ordner, Flags, Suche, doveadm
. "$(dirname "$0")/../lab.sh"
lab_up
for i in 1 2 3; do smtp_roh anna@example.net t39alice@example.com "Mail $i" >/dev/null; done; sleep 3
step "1. Falsche und richtige Anmeldung"
imap_roh t39alice falsch | grep -E 'NO|BAD|a0'
imap_roh t39alice pw-alice | grep -E '^a0' | cut -c1-30
step "2. Ordner anlegen, Nachrichten auflisten, Flags setzen, suchen"
imap_roh t39alice pw-alice 'CREATE Archiv' 'LIST "" "*"' 'SELECT INBOX' 'STORE 1 +FLAGS (\Seen)' 'SEARCH UNSEEN' 'SEARCH SUBJECT "Mail 2"' 'FETCH 1:3 (UID FLAGS)' | grep -vE 'CAPABILITY|PERMANENTFLAGS|UIDVALIDITY|UIDNEXT|OK \[UNSEEN|FLAGS \(\\Answered|Waiting for auth'
step "3. Im Dateisystem: Flags stecken im Dateinamen (cur/, Suffix :2,S = gesehen)"
ls /home/t39alice/Maildir/cur | sed -E 's/^[0-9]+\.[^:]+/<ZEIT.ID>/'
ls /home/t39alice/Maildir/new | wc -l | sed 's/^/ungelesen in new\/: /'
step "4. doveadm: Konten und Postfächer (mit dem privaten Konfigurationsstand)"
cmd doveadm -c $W/dovecot.conf mailbox list -u t39alice
cmd doveadm -c $W/dovecot.conf mailbox status -u t39alice 'messages unseen' INBOX
cmd doveadm -c $W/dovecot.conf search -u t39alice mailbox INBOX subject 'Mail 3'
lab_down
