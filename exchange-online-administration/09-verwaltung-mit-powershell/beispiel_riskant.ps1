# Beispiel (NICHT ausgeführt): enthält absichtlich riskante Muster zum Üben der Prüfung
Connect-ExchangeOnline
$passwort = "Geheim123!"
Get-Mailbox -ResultSize Unlimited | Set-Mailbox -ProhibitSendQuota 10GB
Remove-Mailbox -Identity bernd.test@example.com
New-TransportRule -Name "Alles umleiten" -RedirectMessageTo extern@example.net
Do-Something -Fancy
