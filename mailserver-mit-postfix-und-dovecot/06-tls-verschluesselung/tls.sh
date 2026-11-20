#!/usr/bin/env bash
# TLS: STARTTLS bei SMTP und IMAP, Zertifikat ansehen, Verschlüsselung erzwingen
. "$(dirname "$0")/../lab.sh"
lab_up
step "1. STARTTLS bei SMTP: Zertifikat und Protokoll (openssl s_client)"
echo QUIT | openssl s_client -connect 127.0.0.1:2525 -starttls smtp -brief 2>&1 | grep -E 'Protocol version|Ciphersuite|Peer certificate|Verification'
step "2. STARTTLS bei IMAP"
echo 'a LOGOUT' | openssl s_client -connect 127.0.0.1:1143 -starttls imap -brief 2>&1 | grep -E 'Protocol version|Ciphersuite|Peer certificate|Verification'
step "3. Das selbst signierte Zertifikat: Aussteller, Gültigkeit"
openssl x509 -in $W/cert.pem -noout -subject -issuer -dates | sed -E 's/(notBefore|notAfter)=.*/\1=<Datum>/'
step "4. Verschlüsselung auf dem Mailserver erzwingen (smtpd_tls_security_level=encrypt)"
postconf -c $PF -e 'smtpd_tls_security_level = encrypt'; postfix -c $PF reload >/dev/null 2>&1; sleep 1
smtp_roh anna@example.net t39alice@example.com "ohne TLS" | grep -E '^(220|250 2.1|530|5[0-9][0-9]|4[0-9][0-9])' | head -4
step "5. Mit swaks und STARTTLS wird die Nachricht angenommen"
swaks --server 127.0.0.1:2525 --tls --from anna@example.net --to t39alice@example.com --h-Subject 'mit TLS' 2>&1 | grep -E 'TLS started|<~  250 2.0.0|=== Connection closed'
postconf -c $PF -e 'smtpd_tls_loglevel = 1'; postfix -c $PF reload >/dev/null 2>&1; sleep 1
swaks --server 127.0.0.1:2525 --tls --from anna@example.net --to t39alice@example.com --h-Subject 'mit TLS 2' >/dev/null 2>&1; sleep 1
step "6. Log: TLS-Verbindung (smtpd_tls_loglevel = 1)"
grep -iE 'TLS connection established' $W/maillog | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //'
lab_down
