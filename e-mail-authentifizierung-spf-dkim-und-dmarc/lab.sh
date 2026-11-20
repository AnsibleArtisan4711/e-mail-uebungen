#!/usr/bin/env bash
# lab.sh – Hilfsfunktionen und kleines Labor für die Skripte der Übungsreihe P38 (SPF, DKIM, DMARC)
#
# Ein kleiner DNS-Server (dnsmasq, 127.0.0.1:5353) und ein privater Postfix (SMTP 127.0.0.1:2525) laufen ohne systemd in /tmp/p38.
# Die DNS-Einträge (TXT für SPF, DKIM und DMARC) legen die Skripte mit dns_add an. Domain: example.com (nur Testdaten).
# Im Hyper-V-Labor entspricht das den VMs mail01 (Postfix) und dns01; dort laufen die Dienste über systemd auf den Standardports.
# Nur im Testlabor als root ausführen: legt die Test-Konten t38alice und t38bob an und entfernt sie in lab_down wieder.

W=/tmp/p38
PF=$W/pf
step() { echo; echo "## $*"; }
cmd() { echo "\$ $*"; "$@" 2>&1; return $?; }
# Mail einliefern: smtp_roh <von> <an> <betreff> [Port]
smtp_roh() {
  local von=$1 an=$2 betr=$3 port=${4:-2525}
  { sleep 0.5; printf 'EHLO client.example.net\r\n'; sleep 0.3; printf 'MAIL FROM:<%s>\r\n' "$von"; sleep 0.2; printf 'RCPT TO:<%s>\r\n' "$an"; sleep 0.2
    printf 'DATA\r\n'; sleep 0.2; printf 'From: %s\r\nTo: %s\r\nSubject: %s\r\n\r\nHallo, das ist eine Testnachricht.\r\n.\r\n' "$von" "$an" "$betr"; sleep 0.4; printf 'QUIT\r\n'; sleep 0.2; } | nc -q1 127.0.0.1 "$port"
}
imap_roh() {  # imap_roh <benutzer> <passwort> <befehl...>   (jeder Befehl ein Argument)
  local u=$1 p=$2; shift 2
  { sleep 0.3; printf 'a0 LOGIN %s %s\r\n' "$u" "$p"; local i=1; for c in "$@"; do sleep 0.2; printf 'a%d %s\r\n' $i "$c"; i=$((i+1)); done; sleep 0.2; printf 'z LOGOUT\r\n'; sleep 0.2; } | nc -q1 127.0.0.1 1143 | tr -d '\r'
}

lab_down() {
  postfix -c $PF stop >/dev/null 2>&1
  [ -f $W/dovecot.conf ] && doveadm -c $W/dovecot.conf stop >/dev/null 2>&1
  [ -f $W/dnsmasq.pid ] && kill "$(cat $W/dnsmasq.pid)" 2>/dev/null
  sleep 1; pkill -f "$W/" 2>/dev/null
  for u in t38alice t38bob; do userdel -r $u >/dev/null 2>&1; done
  rm -rf $W; return 0
}

lab_up() {
  lab_down; mkdir -p $W $PF $W/queue $W/data $W/run
  for u in t38alice t38bob; do useradd -m -s /usr/sbin/nologin $u 2>/dev/null; done
  printf 't38alice:{PLAIN}pw-alice\nt38bob:{PLAIN}pw-bob\n' > $W/users
  openssl req -x509 -newkey rsa:2048 -nodes -keyout $W/key.pem -out $W/cert.pem -days 30 -subj "/CN=mail.example.com" >/dev/null 2>&1
  chmod 640 $W/key.pem
  cat > $PF/main.cf <<EOT
queue_directory = $W/queue
data_directory = $W/data
command_directory = /usr/sbin
daemon_directory = /usr/lib/postfix/sbin
mail_owner = postfix
myhostname = mail.example.com
mydomain = example.com
myorigin = \$mydomain
mydestination = \$myhostname, example.com
inet_interfaces = 127.0.0.1
inet_protocols = ipv4
mynetworks = 10.99.99.0/24
home_mailbox = Maildir/
compatibility_level = 3.8
maillog_file = $W/maillog
maillog_file_prefixes = /tmp
smtpd_banner = \$myhostname ESMTP
smtpd_tls_cert_file = $W/cert.pem
smtpd_tls_key_file = $W/key.pem
smtpd_tls_security_level = may
smtp_tls_security_level = may
smtpd_sasl_type = dovecot
smtpd_sasl_path = private/auth
transport_maps = hash:$PF/transport
alias_maps = hash:$PF/aliases
virtual_alias_maps = hash:$PF/virtual
EOT
  # Ziel example.net: absichtlich nicht erreichbar (Port 9, Verbindung abgelehnt) -> Mails bleiben in der Warteschlange
  echo 'example.net smtp:[127.0.0.1]:9' > $PF/transport; postmap $PF/transport
  printf 'postmaster: t38alice\nhilfe: t38alice, t38bob\n' > $PF/aliases; postalias $PF/aliases
  : > $PF/virtual; postmap $PF/virtual
  cat > $PF/master.cf <<'EOT'
127.0.0.1:2525 inet n - n - - smtpd
127.0.0.1:5587 inet n - n - - smtpd
  -o smtpd_tls_security_level=encrypt
  -o smtpd_sasl_auth_enable=yes
  -o smtpd_relay_restrictions=permit_sasl_authenticated,reject
pickup    unix  n       -       n       60      1       pickup
cleanup   unix  n       -       n       -       0       cleanup
qmgr      unix  n       -       n       300     1       qmgr
tlsmgr    unix  -       -       n       1000?   1       tlsmgr
rewrite   unix  -       -       n       -       -       trivial-rewrite
bounce    unix  -       -       n       -       0       bounce
defer     unix  -       -       n       -       0       bounce
trace     unix  -       -       n       -       0       bounce
verify    unix  -       -       n       -       1       verify
flush     unix  n       -       n       1000?   0       flush
proxymap  unix  -       -       n       -       -       proxymap
smtp      unix  -       -       n       -       -       smtp
relay     unix  -       -       n       -       -       smtp
showq     unix  n       -       n       -       -       showq
error     unix  -       -       n       -       -       error
retry     unix  -       -       n       -       -       error
discard   unix  -       -       n       -       -       discard
local     unix  -       n       n       -       -       local
virtual   unix  -       n       n       -       -       virtual
anvil     unix  -       -       n       -       1       anvil
scache    unix  -       -       n       -       1       scache
postlog   unix-dgram n  -       n       -       1       postlogd
EOT
  cat > $W/dovecot.conf <<EOT
base_dir = $W/run
log_path = $W/dovecot.log
protocols = imap
listen = 127.0.0.1
ssl = yes
ssl_cert = <$W/cert.pem
ssl_key = <$W/key.pem
disable_plaintext_auth = no
mail_location = maildir:~/Maildir
passdb {
  driver = passwd-file
  args = scheme=PLAIN username_format=%u $W/users
}
userdb {
  driver = passwd
}
service imap-login {
  inet_listener imap {
    port = 1143
  }
  inet_listener imaps {
    port = 0
  }
}
service auth {
  unix_listener $W/queue/private/auth {
    mode = 0660
    user = postfix
    group = postfix
  }
}
EOT
  cat > $W/dnsmasq.conf <<EOT
port=5353
listen-address=127.0.0.1
bind-interfaces
no-resolv
no-hosts
pid-file=$W/dnsmasq.pid
log-facility=$W/dnsmasq.log
local=/example.com/
host-record=mail.example.com,127.0.0.1
host-record=kein-mx.example.com,127.0.0.4
mx-host=example.com,mail.example.com,10
EOT
  mkdir -p $W/queue/private
  postfix -c $PF set-permissions >/dev/null 2>&1
  postfix -c $PF start >/dev/null 2>&1 </dev/null
  dovecot -c $W/dovecot.conf >/dev/null 2>&1 </dev/null
  dnsmasq -C $W/dnsmasq.conf >/dev/null 2>&1 </dev/null
  for i in 1 2 3 4 5 6 7 8; do ss -ltn | grep -q ':2525 ' && ss -ltn | grep -q ':1143 ' && break; sleep 1; done
  # Dovecot legt den Auth-Socket erst nach dem Start an; Postfix stellt dann Verbindung her
}

# dns_add "<dnsmasq-Zeile>": Eintrag hinzufügen und dnsmasq neu starten, z. B. dns_add 'txt-record=example.com,"v=spf1 mx -all"'
dns_add() {
  echo "$1" >> $W/dnsmasq.conf
  [ -f $W/dnsmasq.pid ] && kill "$(cat $W/dnsmasq.pid)" 2>/dev/null; sleep 0.5
  dnsmasq -C $W/dnsmasq.conf >/dev/null 2>&1 </dev/null; sleep 0.7
}
# Python-Skripte fragen diesen DNS-Server (siehe dnsconf.py)
# dns_del "<Muster>": Zeilen mit dem Muster aus der dnsmasq-Konfiguration entfernen und neu starten (z. B. einen DKIM-Schlüssel zurückziehen)
dns_del() {
  sed -i "\\#$1#d" $W/dnsmasq.conf
  [ -f $W/dnsmasq.pid ] && kill "$(cat $W/dnsmasq.pid)" 2>/dev/null; sleep 0.5
  dnsmasq -C $W/dnsmasq.conf >/dev/null 2>&1 </dev/null; sleep 0.7
}
