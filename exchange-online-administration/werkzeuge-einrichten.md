# Labor und Werkzeuge einrichten

*Erstellt am 14.12.2026. Die Skripte wurden im Cloud-Container ausgeführt; ein Test-Tenant wurde nicht aufgebaut.*

## Arbeitsumgebung

| Name | Rolle |
|---|---|
| Arbeitsrechner | Bash und Python 3 für die Modelle (`python3 --version`) |
| Test-Tenant | Microsoft-365-Mandant mit Exchange Online, **kein produktiver Tenant** |

Laufzeit, Kosten und Bedingungen eines Test-Tenants vorab bei Microsoft prüfen; sie wurden hier nicht gelesen.

## Vorbereiten

1. Für die Skripte genügen Bash und Python 3. Es ist keine Anmeldung und kein Netz nötig.
2. Für die Schritte „Im Test-Tenant“: Exchange Admin Center unter `https://admin.exchange.microsoft.com`; passende Rolle (Learn nennt für die Nachrichtenverfolgung die Rollengruppe *Organization Management* oder die Entra-Rolle *Exchange Administrator*; der Globale Administrator soll vermieden werden).
3. Für PowerShell: Das Modul `ExchangeOnlineManagement` aus dem PowerShell Gallery (`Install-Module -Name ExchangeOnlineManagement`, laut Learn mit `-Scope CurrentUser` ohne Administratorrechte), Verbindung mit `Connect-ExchangeOnline`. Nicht ausgeführt.
4. Menüwege nach Microsoft Learn (Stand 14.12.2026); die Oberfläche ändert sich häufig.

## Testdaten

Die Skripte lesen nur ihre eigenen Beispieldateien (`postfaecher.csv`, `beispiel_trace.csv`, `.ps1`-Beispiele) und legen höchstens `/tmp/p37.bin` an (Modul 01, wird gelöscht). Alle Adressen liegen in `example.com`, `example.net` und `example.org`. Eigene Versuche gehören in Kopien unter `/tmp`.

## Aufräumen

Kopien unter `/tmp` löschen. Im Test-Tenant: Testpostfächer, Testregeln und Connectoren nach der Übung entfernen.
