#!/usr/bin/env bash
# Relay-Regeln und Warteschlange: offenes Relay erkennen und schließen, Warteschlange lesen, Nachricht ansehen, löschen, neu zustellen
. "$(dirname "$0")/../lab.sh"
lab_up
R() { swaks --server 127.0.0.1:2525 --from anna@example.net --to fremd@example.org --h-Subject "Relay-Test" 2>&1 | grep -E '^<[~*-]+ +(250 2.1.5|454|554|250 2.0.0)' | head -2; }
step "1. Relay-Test mit den Einstellungen des Kurses (mynetworks ohne 127.0.0.0/8)"
R
step "2. Fehler im Lab: mynetworks = 0.0.0.0/0 (jeder darf weiterleiten = offenes Relay!)"
postconf -c $PF -e 'mynetworks = 0.0.0.0/0'; postfix -c $PF reload >/dev/null 2>&1; sleep 1
R
step "3. Korrektur: mynetworks wieder eng fassen"
postconf -c $PF -e 'mynetworks = 10.99.99.0/24'; postfix -c $PF reload >/dev/null 2>&1; sleep 1
R
postsuper -c $PF -d ALL >/dev/null 2>&1
step "4. Zustellung an ein nicht erreichbares Ziel (example.net) bleibt in der Warteschlange"
for z in bernd carla; do swaks --server 127.0.0.1:5587 --tls --auth PLAIN --auth-user t39alice --auth-password pw-alice --from t39alice@example.com --to $z@example.net --h-Subject "Warteschlange $z" >/dev/null 2>&1; done; sleep 4
postqueue -c $PF -p | sed -E 's/^[0-9A-F]+/<ID>/; s/(Fri|Sat|Sun|Mon|Tue|Wed|Thu) [A-Z][a-z]{2} +[0-9]+ [0-9:]+/<Zeit>/'
step "5. Eintrag in der Warteschlange als JSON (postqueue -j, gekürzt)"
postqueue -c $PF -j | python3 -c 'import sys,json
for l in sys.stdin:
    d=json.loads(l); print({k:d[k] for k in ("queue_name","message_size","sender")}, [(r["address"],r["delay_reason"]) for r in d["recipients"]])'
step "6. Nachricht ansehen, eine löschen, Rest neu versuchen"
ID=$(postqueue -c $PF -j | python3 -c 'import sys,json; print(json.loads(sys.stdin.readline())["queue_id"])' 2>/dev/null)
[ -n "$ID" ] || { echo "keine Nachricht in der Warteschlange"; lab_down; exit 1; }
postcat -c $PF -q $ID | grep -E '^(sender|recipient|Subject)'
postsuper -c $PF -d $ID 2>&1 | sed -E 's/[0-9A-F]{10,11}/<ID>/'
postqueue -c $PF -f; sleep 2
postqueue -c $PF -p | tail -1
step "7. Protokoll: Zustellversuche"
grep -E 'status=(deferred|bounced)' $W/maillog | sed -E 's/^[A-Za-z]+ +[0-9]+ [0-9:]+ //; s/[0-9A-F]{10,11}:/<ID>:/; s/delay=[0-9.]+, delays=[0-9/.]+, //' | head -3 | cut -c1-210
lab_down
