#!/usr/bin/env bash
# Spam- und Missbrauchsschutz auf Postfix-Ebene: HELO-Pflicht, Absender-Prüfung, header_checks, Rate-Limit. (SpamAssassin/ClamAV/Rspamd werden hier NICHT ausgeführt.)
. "$(dirname "$0")/../lab.sh"
lab_up
roh() { { sleep 0.4; printf "$1"; sleep 0.8; } | nc -q1 127.0.0.1 2525 | tr -d '\r'; }
step "1. Ohne Schutzregeln wird jeder Absender angenommen (Ausgangslage)"
roh 'EHLO x\r\nMAIL FROM:<irgendwer>\r\nRCPT TO:<t39alice@example.com>\r\nQUIT\r\n' | grep -E '^(250 2.1.0|250 2.1.5|5[0-9][0-9]|4[0-9][0-9])'
step "2. Regeln einschalten: HELO verlangen, vollständige Namen, header_checks"
echo '/^Subject:.*GEWINN/  REJECT Nachricht passt auf Spam-Muster' > $PF/header_checks
postconf -c $PF -e 'smtpd_helo_required = yes' \
  'smtpd_helo_restrictions = permit_mynetworks, reject_non_fqdn_helo_hostname, reject_invalid_helo_hostname' \
  'smtpd_sender_restrictions = reject_non_fqdn_sender' \
  "header_checks = regexp:$PF/header_checks"
postfix -c $PF reload >/dev/null 2>&1; sleep 1
step "3. HELO ohne vollständigen Namen"
roh 'EHLO x\r\nMAIL FROM:<anna@example.net>\r\nRCPT TO:<t39alice@example.com>\r\nQUIT\r\n' | grep -E '^(250 2.1|5[0-9][0-9]|4[0-9][0-9])'
step "4. Absender ohne Domain"
roh 'EHLO client.example.net\r\nMAIL FROM:<irgendwer>\r\nRCPT TO:<t39alice@example.com>\r\nQUIT\r\n' | grep -E '^(250 2.1|5[0-9][0-9]|4[0-9][0-9])'
step "5. Betreff passt auf header_checks"
smtp_roh anna@example.net t39alice@example.com "Sie haben GEWINN erzielt" | grep -E '^(250 2.0.0|5[0-9][0-9]|4[0-9][0-9])'
step "6. Normale Nachricht geht durch"
smtp_roh anna@example.net t39alice@example.com "Termin am Montag" | grep -E '^(250 2.0.0|5[0-9][0-9]|4[0-9][0-9])'
step "7. Rate-Limit: höchstens 3 Nachrichten pro Minute von einem Client (smtpd_client_message_rate_limit = 3)"
postconf -c $PF -e 'smtpd_client_message_rate_limit = 3' 'anvil_rate_time_unit = 60s'; postfix -c $PF stop >/dev/null 2>&1; sleep 2; postfix -c $PF start >/dev/null 2>&1 </dev/null; sleep 3
for i in 1 2 3 4 5; do printf "Nachricht $i: "; smtp_roh anna@example.net t39alice@example.com "Serie $i" | grep -E '^(250 2.0.0|5[0-9][0-9]|4[0-9][0-9])' | cut -c1-80 | head -1; done
step "8. Protokoll der Ablehnungen"
grep -E 'reject:|rate limit' $W/maillog | awk '!s[$NF$5]++' | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //; s/[0-9A-F]{10,11}:/<ID>:/; s/proto=ESMTP.*//' | cut -c1-200
lab_down
