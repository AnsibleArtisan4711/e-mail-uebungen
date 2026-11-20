#!/usr/bin/env bash
# Fälschung ohne Authentifizierung: Umschlag-Absender und From-Zeile sind frei wählbar; der Empfangsserver prüft nichts
. "$(dirname "$0")/../lab.sh"
lab_up
step "1. Normale Nachricht: Umschlag und From-Zeile stimmen überein"
swaks --server 127.0.0.1:2525 --from anna@example.net --to t38alice@example.com --h-From 'Anna <anna@example.net>' --h-Subject 'Normale Nachricht' --body 'Hallo' >/dev/null 2>&1
step "2. Gefälschte Nachricht: From-Zeile nennt chef@example.com, Umschlag nennt einen anderen Absender"
swaks --server 127.0.0.1:2525 --from zufall@example.org --to t38alice@example.com --h-From 'Chef <chef@example.com>' --h-Subject 'Bitte dringend überweisen' --body 'Das ist ein Test mit erfundenen Daten.' 2>&1 | grep -E '^<[~*-]+ +(250 2.0.0|5[0-9][0-9])'
sleep 2
step "3. Was das Postfach zeigt (Kopfzeilen, die ein E-Mail-Programm benutzt)"
for f in /home/t38alice/Maildir/new/*; do echo "--- Datei"; grep -E '^(Return-Path|From|Subject|Authentication-Results|DKIM-Signature|Received-SPF):' "$f" | cut -c1-90; done
step "4. Der Server hat die Herkunft nicht geprüft: im Protokoll steht nur die Zustellung"
grep -E 'from=<|status=sent' $W/maillog | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //; s/[0-9A-F]{10,11}:/<ID>:/; s/, size=.*//; s/, relay=.*//; s/delay.*status/status/' | cut -c1-120
lab_down
