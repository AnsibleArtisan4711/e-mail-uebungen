# Beispiel (NICHT ausgeführt): Postfächer einer CSV-Datei anzeigen und Kontingent prüfen, nur lesend
Connect-ExchangeOnline -UserPrincipalName admin@example.com
$liste = Import-Csv -Path .\postfaecher.csv -Delimiter ';'
foreach ($z in $liste) {
    Get-Mailbox -Identity $z.smtp | Select-Object DisplayName, PrimarySmtpAddress, ProhibitSendQuota
}
Set-Mailbox -Identity anna.beispiel@example.com -ProhibitSendQuota 49GB -WhatIf
Disconnect-ExchangeOnline -Confirm:$false
