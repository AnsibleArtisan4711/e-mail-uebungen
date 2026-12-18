# E-Mail – Übungsreihen

Praxisübungen zu E-Mail: Exchange Online, Authentifizierung mit SPF, DKIM und DMARC sowie ein eigener Mailserver mit Postfix und Dovecot. Jede Reihe liegt in einem eigenen Ordner mit Modulen, Material und Skripten.

## Reihen

| Ordner | Thema | Stand |
|---|---|---|
| [`exchange-online-administration/`](exchange-online-administration/) | Exchange Online Administration (P37): 10 Module, 110 Unterrichtseinheiten | Entwurf, Python-Modelle im Container ausgeführt, kein Tenant und keine PowerShell verwendet |
| [`e-mail-authentifizierung-spf-dkim-und-dmarc/`](e-mail-authentifizierung-spf-dkim-und-dmarc/) | E-Mail-Authentifizierung: SPF, DKIM und DMARC (P38): 11 Module | Entwurf, Skripte mit Postfix, dnsmasq, OpenDKIM-Werkzeugen, pyspf und dkimpy im Container ausgeführt, Hyper-V nicht |
| [`mailserver-mit-postfix-und-dovecot/`](mailserver-mit-postfix-und-dovecot/) | Mailserver mit Postfix und Dovecot (P39): 10 Module, 110 Unterrichtseinheiten | Entwurf, Skripte mit privaten Postfix- und Dovecot-Instanzen im Container ausgeführt, Hyper-V nicht |
| [`e-mail-routing-smtp-und-mail-security/`](e-mail-routing-smtp-und-mail-security/) | E-Mail-Routing, SMTP und Mail Security: 12 Module, 108 Unterrichtseinheiten | Entwurf, Skripte mit privaten Postfix-Instanzen, BIND, OpenSSL, pyspf und dkimpy im Container ausgeführt, Exchange und Hyper-V nicht |

## Lizenz

- Skripte: MIT, siehe [`LICENSE`](LICENSE)
- Texte: CC BY 4.0, siehe [`LICENSE-DOCS.md`](LICENSE-DOCS.md)

Microsoft, Exchange, Windows und Hyper-V sind Marken der Microsoft Corporation, Ubuntu ist eine Marke von Canonical Ltd. Dieses Repository steht in keiner Verbindung zu den Markeninhabern. Der Teststatus jeder Reihe steht in deren README.
