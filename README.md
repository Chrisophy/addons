# addons – Kodi-Addons von IT('s) Possible

Eigene Kodi-Addons. Funktioniert in **Kodi** und in **MovieScout**.

## Addons

| Addon | Beschreibung |
|---|---|
| `plugin.video.exploreorg` | Live-Cams von explore.org auf Deutsch |

## Verwenden

**In MovieScout:** Quellen & System, „Kodi-Repository durchsuchen …“, „Repositories verwalten“, diese Adresse eintragen:

```
https://github.com/Chrisophy/addons
```

**In Kodi:** `zips/repository.itspossible/repository.itspossible-2026.11.30.zip` herunterladen, in Kodi unter Addons, „Aus ZIP-Datei installieren“ wählen. Danach erscheinen die Addons unter „Aus Repository installieren“.

## Neues Addon einstellen

1. Die fertige Addon-ZIP (Ordner `plugin.video.name` mit `addon.xml` darin) oben im Hauptordner hochladen („Add files via upload“) und speichern.
2. Der Ablauf „Repository aktualisieren“ sortiert die ZIP nach `zips/<Kennung>/` ein und erneuert `zips/addons.xml` samt Prüfsumme. Das dauert etwa eine Minute.
3. Für ein Update dasselbe mit der neuen Version. Ältere ZIPs bleiben liegen, im Index steht immer die neueste.

Von Hand: `python erzeugen.py` (macht dasselbe).

## Hinweis

Die Addons hosten keine Inhalte. Nutzung auf eigene Verantwortung.
