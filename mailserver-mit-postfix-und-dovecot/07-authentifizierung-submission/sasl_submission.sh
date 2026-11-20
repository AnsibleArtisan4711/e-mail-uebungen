#!/usr/bin/env bash
# Authentifizierung: Submission-Port mit TLS und SASL (Postfix fragt Dovecot), Erfolg, falsches Passwort, ohne TLS
. "$(dirname "$0")/../lab.sh"
lab_up
S="swaks --server 127.0.0.1:5587 --from t39alice@example.com --to t39bob@example.com"
step "1. Ohne TLS und ohne Anmeldung (Port 5587 verlangt beides)"
$S --h-Subject 'ohne alles' 2>&1 | grep -E '^<[~*-]+ +[45][0-9][0-9] ' | head -3
step "2. Mit TLS, aber ohne Anmeldung"
$S --tls --h-Subject 'ohne Login' 2>&1 | grep -E '^<[~*-]+ +[45][0-9][0-9] ' | head -3
step "3. Mit TLS und falschem Passwort"
swaks --server 127.0.0.1:5587 --tls --auth PLAIN --auth-user t39alice --auth-password falsch --from t39alice@example.com --to t39bob@example.com 2>&1 | grep -E '^<[~*-]+ +[45][0-9][0-9] ' | head -3
step "4. Mit TLS und richtigem Passwort"
swaks --server 127.0.0.1:5587 --tls --auth PLAIN --auth-user t39alice --auth-password pw-alice --from t39alice@example.com --to t39bob@example.com --h-Subject 'mit Login' 2>&1 | grep -E 'Authentication successful|<~  235|<~  250 2.0.0'
step "5. Relay nach außen nur mit Anmeldung"
swaks --server 127.0.0.1:5587 --tls --auth PLAIN --auth-user t39alice --auth-password pw-alice --from t39alice@example.com --to extern@example.net 2>&1 | grep -E '<~  250 2.0.0|<\*\*'
step "6. Im Protokoll steht der angemeldete Benutzer (sasl_username)"
sleep 1; grep -E 'sasl_username|authentication failed' $W/maillog | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //; s/[0-9A-F]{10,11}:/<ID>:/' | cut -c1-170
lab_down
