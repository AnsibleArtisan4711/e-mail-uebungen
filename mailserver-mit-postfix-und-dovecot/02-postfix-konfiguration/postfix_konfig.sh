#!/usr/bin/env bash
# Postfix-Konfiguration lesen und ändern: postconf -n, -d, -e, postfix check, Neuladen
. "$(dirname "$0")/../lab.sh"
lab_up
step "1. Nur geänderte Parameter (postconf -n) – Auszug"
postconf -c $PF -n | grep -E '^(myhostname|mydomain|myorigin|mydestination|mynetworks|home_mailbox|inet_interfaces|smtpd_tls_security_level) ='
step "2. Standardwert und Wirkung eines Parameters"
cmd postconf -c $PF -d smtpd_banner
cmd postconf -c $PF smtpd_banner
step "3. Parameter ändern (postconf -e), Konfiguration prüfen und neu laden"
cmd postconf -c $PF -e 'smtpd_banner = Willkommen auf $myhostname'
cmd postfix -c $PF check
cmd postfix -c $PF reload
sleep 1; printf 'QUIT\r\n' | nc -q1 127.0.0.1 2525
step "4. Ein Tippfehler im Parameternamen"
cmd postconf -c $PF -e 'smtpd_bannr = x'
echo '$ postfix -c $PF check'; postfix -c $PF check 2>&1 | sort -u
postconf -c $PF -X smtpd_bannr
step "5. Dienste aus master.cf (postconf -M, Auszug)"
postconf -c $PF -M | grep -E '^(127.0.0.1:2525|127.0.0.1:5587|pickup|qmgr|local) '
lab_down
