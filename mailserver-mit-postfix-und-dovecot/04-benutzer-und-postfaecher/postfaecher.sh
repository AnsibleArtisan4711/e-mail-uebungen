#!/usr/bin/env bash
# Benutzer, Postfächer, Aliase: lokale Konten, Maildir, aliases und virtual, unbekannter Empfänger
. "$(dirname "$0")/../lab.sh"
lab_up
step "1. Konto und Postfach: Maildir-Struktur (wird beim ersten Zustellen angelegt)"
smtp_roh anna@example.net t39alice@example.com "Mail 1" >/dev/null; sleep 2
cmd find /home/t39alice/Maildir -maxdepth 1 -mindepth 1 -printf '%f\n' | sort
step "2. Alias aus /etc/aliases-Datei (hier $PF/aliases): hilfe -> t39alice und t39bob"
cmd cat $PF/aliases
cmd postmap -q hilfe hash:$PF/aliases 2>&1 || true
cmd postalias -q hilfe hash:$PF/aliases
smtp_roh anna@example.net hilfe@example.com "An die Hilfe" >/dev/null; sleep 2
echo "Eingang t39alice: $(ls /home/t39alice/Maildir/new | wc -l) Nachricht(en); Eingang t39bob: $(ls /home/t39bob/Maildir/new | wc -l) Nachricht(en)"
step "3. Virtueller Alias (virtual_alias_maps): info@example.com -> t39bob"
echo 'info@example.com t39bob@example.com' > $PF/virtual; postmap $PF/virtual; postfix -c $PF reload >/dev/null 2>&1; sleep 1
cmd postmap -q info@example.com hash:$PF/virtual
smtp_roh anna@example.net info@example.com "An info" >/dev/null; sleep 2
echo "Eingang t39bob: $(ls /home/t39bob/Maildir/new | wc -l) Nachricht(en)"
step "4. Unbekannter Empfänger wird schon beim SMTP-Dialog abgelehnt"
smtp_roh anna@example.net unbekannt@example.com "gibt es nicht" | grep -E '^(250 2.1.5|550|5[0-9][0-9]|4[0-9][0-9])'
step "5. Warum der Empfänger geprüft wird: local_recipient_maps"
cmd postconf -c $PF local_recipient_maps
lab_down
