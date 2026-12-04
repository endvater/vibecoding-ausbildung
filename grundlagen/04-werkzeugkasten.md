# Werkzeugkasten: Prüfwerkzeuge und Blender

Stand: 4. Dezember 2026. Versionen und Lizenzen stammen von den verlinkten Projektseiten.

Roblox Studio, ein KI-Agent und GitHub reichen für alle sieben Stufen. Dieses Kapitel beschreibt, was darüber hinaus die Arbeit sauberer macht: Programme, die Code automatisch prüfen, und Blender für eigene 3D-Figuren. Alle hier genannten Programme sind kostenlos, laufen auf dem eigenen Rechner und brauchen kein Konto. Eine Altersgrenze gibt es deshalb nicht. Ausnahmen stehen dabei.

## Warum Prüfwerkzeuge

Ein Agent schreibt schnell viel Code. Ein Kind kann nicht jede Zeile lesen. Prüfwerkzeuge lesen jede Zeile, immer gleich gründlich, in Sekunden. Sie finden Tippfehler, vergessene Variablen und falsche Typen. Sie finden nicht, ob das Spiel Spaß macht oder ob eine Figur richtig aussieht. Das bleibt Aufgabe des Spieltests.

Die Reihenfolge im Kurs: erst selbst prüfen lernen (Stufe 3), dann Werkzeuge dazunehmen, dann die Werkzeuge bei jedem Pull Request automatisch laufen lassen (Stufe 5).

## Die Prüfwerkzeuge

| Werkzeug | Was es tut | Stand | Lizenz | Quelle |
| --- | --- | --- | --- | --- |
| Script Analysis in Roblox Studio | zeigt Fehler und Warnungen schon beim Schreiben; mit `--!strict` in der ersten Zeile prüft es auch Typen | in Studio eingebaut | – | [Roblox: Type Checking](https://create.roblox.com/docs/luau/type-checking) |
| StyLua | bringt Code in eine einheitliche Form: Einrückung, Zeilenlänge, Klammern | 2.6.0 | MPL-2.0 | [StyLua](https://github.com/JohnnyMorganz/StyLua) |
| Selene | sucht typische Fehler: unbenutzte Variablen, überdeckte Namen, veraltete Funktionen | 0.33.0 | MPL-2.0 | [Selene](https://github.com/Kampfkarren/selene) |
| luau-lsp | prüft Typen mit Kenntnis der Roblox-Funktionen; `luau-lsp analyze` läuft auch ohne Editor | 1.70.1 | MIT | [luau-lsp](https://github.com/JohnnyMorganz/luau-lsp) |
| Jest Roblox | automatische Tests: Code, der anderen Code ausprobiert und meldet, ob das Ergebnis stimmt | 3.21.0 | MIT | [Jest Roblox](https://github.com/Roblox/jest-roblox) |
| Rokit | installiert die Werkzeuge oben in festen Versionen, bei allen im Team gleich | 1.2.0 | MIT | [Rokit](https://github.com/rojo-rbx/rokit) |
| Rojo | überträgt Dateien aus dem Repo nach Roblox Studio und zurück | 7.7.1 | MPL-2.0 | [Rojo](https://github.com/rojo-rbx/rojo) |

Zwei ältere Namen tauchen in Anleitungen noch auf und sind abgelöst: TestEZ (archiviert, Nachfolger Jest Roblox) und Aftman (archiviert, Nachfolger Rokit).

### Was wofür

| Frage | Werkzeug |
| --- | --- |
| Sieht der Code überall gleich aus? | StyLua |
| Gibt es Leichtsinnsfehler? | Selene |
| Passen die Typen zusammen? | Script Analysis, luau-lsp |
| Rechnet die Funktion richtig? | Jest Roblox |
| Haben alle im Team dieselben Versionen? | Rokit |

### Reihenfolge der Einführung

1. `--!strict` in neuen Skripten und der Blick in Script Analysis. Braucht nichts außer Studio.
2. StyLua. Ein Befehl, ein sichtbares Ergebnis, kein Streit über Einrückung mehr.
3. Selene. Die Meldungen gemeinsam lesen und entscheiden: Fehler oder Absicht.
4. Beide in die automatische Prüfung des Repos aufnehmen (Stufe 5, Einheit 5.6).
5. `luau-lsp analyze` und Tests mit Jest Roblox, wenn das Team sicher ist.

### Grenzen und Ausnahmen

- Jest Roblox läuft innerhalb von Roblox. Für den Lauf außerhalb von Studio braucht es einen API-Schlüssel von Roblox. Den legt ein Erwachsener an, und er gehört nicht ins Repo.
- Ein Werkzeug, das vom ersten Tag an hundert Meldungen zeigt, wird ignoriert. Mit wenigen Regeln beginnen und den Altbestand nach und nach aufräumen.
- Grün heißt: Diese Prüfungen haben nichts gefunden. Es heißt nicht: Das Spiel funktioniert.

## Blender

[Blender](https://www.blender.org) ist ein freies Programm für 3D-Modelle (Lizenz GPL, kein Konto, keine Altersgrenze). Im Plan dient die Fassung 4.5 LTS als Bezug. In Roblox Studio entstehen Figuren aus Blöcken, Kugeln und Keilen. In Blender entstehen geschwungene Formen, schräge Platten, Klingen: alles, was aus Blöcken eckig bleibt.

### Was Roblox verlangt

| Regel | Wert | Quelle |
| --- | --- | --- |
| Dateiformate für den Import | `.fbx`, `.gltf`, `.obj` | [3D Importer](https://create.roblox.com/docs/art/modeling/3d-importer) |
| Dreiecke pro Teil | höchstens 20.000 | [Mesh-Vorgaben](https://create.roblox.com/docs/art/modeling/specifications) |
| Material pro Teil | eines | ebenda |
| Besitz | Ein hochgeladenes Modell gehört dem Konto oder der Gruppe, die es hochlädt. Ein Spiel kann nur eigene oder freigegebene Modelle laden. | [Asset-Rechte](https://create.roblox.com/docs/projects/assets/privacy) |

Jedes hochgeladene Modell durchläuft die Moderation von Roblox. Das Hochladen macht, wem das Spiel gehört. Unter 13 Jahren macht es der Erwachsene.

Es gibt ein [Blender-Plugin von Roblox](https://github.com/Roblox/roblox-blender-plugin), das Modelle direkt überträgt. Es verlangt die Anmeldung mit dem Roblox-Konto. Der Weg über eine exportierte Datei kommt ohne aus.

### Zwei Wege zum Modell

**Mit der Maus.** Der übliche Weg. Blender hat eine steile Lernkurve; für die ersten Stunden reichen Würfel, Skalieren, Verschieben und Extrudieren.

**Als Skript.** Blender lässt sich mit Python steuern. Ein Agent schreibt ein Skript, Blender führt es ohne Fenster aus, baut das Modell, rendert Bilder und schreibt die Datei für Roblox. Das passt zum Kurs: Das Kind beschreibt die Figur, der Agent schreibt das Skript, das Kind prüft die Bilder. Das Skript liegt im Repo, jede Änderung ist nachvollziehbar, und die Figur lässt sich jederzeit neu erzeugen.

In der Praxis erprobt: eine Bossfigur aus sechs Teilen mit zusammen 2.340 Dreiecken, als Skript gebaut und gerendert. Nicht erprobt ist bisher der Import dieser Figur in Roblox Studio.

### Was dabei zu lernen ist

- Ein Teil hat in Roblox eine Farbe. Eine dreifarbige Figur besteht aus mindestens drei Teilen.
- Teile, die sich im Spiel bewegen sollen, bleiben eigene Teile und bekommen feste Namen. Diese Namen sind eine Abmachung zwischen Modell und Code.
- Zahlen prüfen reicht nicht. Die Dreieckszahl kann stimmen und der Kopf trotzdem zu klein sein. Bilder ansehen gehört zur Abnahme.
- Der Code braucht einen Rückfall: Fehlt das Modell oder lädt es nicht, zeigt das Spiel die alte Figur.
- Stil ja, Kopie nein. Das gilt für Modelle wie für Namen: keine Figuren aus Filmen, Serien oder anderen Spielen nachbauen.

## Wo das im Plan steht

| Stufe | Einheit |
| --- | --- |
| [3 Prüfen](../stufen/stufe-3-pruefen.md) | 3.9 Werkzeuge, die mitlesen |
| [5 Zusammenarbeiten](../stufen/stufe-5-zusammenarbeiten.md) | 5.6 Automatische Prüfung |
| [6 Gestalten](../stufen/stufe-6-gestalten.md) | 6.9 Eine eigene Figur, 6.10 Die Figur im Spiel |

## Nicht geprüft

- Die Prüfwerkzeuge sind recherchiert, im Kurs aber noch nicht eingesetzt. Versionen und Lizenzen stammen von den Projektseiten.
- Der Import eines Blender-Modells in Roblox Studio samt Moderation.
- Das Blender-Plugin von Roblox.
- Ob Blender auf schwachen Schulrechnern flüssig läuft.
