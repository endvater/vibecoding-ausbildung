# Tower-Defense-Beispiel zu Mission 2 – Welchen Gegner trifft dein Turm zuerst?

Dieses Beispiel gehört zur [offenen Werkstattmission 2](werkstatt-2.md).

Zwei Gegner laufen von links nach rechts auf die Basis zu. Gegner 1 ist weiter vorn, Gegner 2 läuft näher am Chrono Runner vorbei. Dein Team möchte, dass dieser Turm die Straße direkt neben sich bewacht. Wen soll sein erster Schuss treffen?

[Schulungsvideo ansehen (57 Sekunden)](../material/videos/mission-2/mission-2.mp4) · [Deutsche Untertitel](../material/videos/mission-2/mission-2.de.vtt) · [Sprechertext](../material/videos/mission-2/sprechertext.txt)

## Vorbereitung für die Lehrkraft

Plant etwa 45 Minuten für zwei Lernende an einem Gerät ein. Ihr braucht Roblox Studio, Codex und für die einmalige Vorbereitung Python 3. Ladet die [Cyber-TD-Projektkopie am getesteten Stand](https://github.com/Bommel130/cyber_td/tree/bab321e) und das Kursrepository herunter. Führt im Kursordner den folgenden Befehl aus. Ersetzt den ersten Pfad durch den Speicherort eurer Place-Datei. Unter Windows könnt ihr `py -3` statt `python3` verwenden.

```sh
python3 material/mission-2/spieltest.py "/Pfad/zu/cyber_td/roblox-studio/CyberpunkTDX_Demo.rbxlx" "./mission-2-test"
```

Der [Versuchsaufbau](../material/mission-2/spieltest.py) erzeugt die Startdatei `Mission2-FIRST.rbxlx` und die Vergleichslösung `Mission2-CLOSEST.rbxlx` in einem neuen Ordner. Öffnet zuerst die Startdatei. Nach F5 startet automatisch eine kurze Welle auf Neon Skyway. Nach dem Kartenaufbau erscheinen zwei Chrome Ripper. Sobald der erste Gegner die vereinbarte Markierung auf der Straße erreicht und der zweite erschienen ist, setzt der Test einen Chrono Runner an dieselbe feste Stelle. Im Video markieren die Zahlen ihre Startreihenfolge. Unter **Output** protokolliert der Server den ersten Schuss und die beiden Kandidaten. Mit Umschalt+F5 beendet ihr den Versuch.

## Eure Spielrunde

1. **Vorhersagen · 5 Minuten.** Skizziert eine Straße, einen Turm und zwei Gegner. Markiert mit zwei Farben, wer weiter auf dem Weg ist und wer näher am Turm steht. Sagt vor dem Start, welchen Gegner ihr bei der Regel `FIRST` erwartet.
2. **Beobachten · 8 Minuten.** Startet die FIRST-Datei. Wer verliert zuerst Lebenspunkte? Sucht im Output nach `MISSION2 FIRST Ziel`. Die Zahl hinter `Enemy_` entspricht in diesem Versuch der Startnummer. Haltet eure Beobachtung fest.
3. **Codex beauftragen · 12 Minuten.** Beschreibt den Wunsch in eigenen Worten. Ein möglicher Auftrag lautet: „Ein neuer Chrono Runner soll den Gegner in Reichweite wählen, der ihm am nächsten ist. Nutze den vorhandenen Modus CLOSEST. Behalte die Startregel der anderen Turmtypen und die manuelle Umschaltung bei. Zeig uns die Änderung.“ Codex kann in der Projektkopie die Stelle in `roblox-studio/src/ServerScriptService/GameManager.server.luau` bearbeiten. Stoppt den Spieltest, speichert die FIRST-Datei als eigene Arbeitskopie und übertragt die geänderte Zuweisung im Studio-Explorer nach **ServerScriptService → GameManager**. Sucht dort im Abschnitt für das Platzieren eines Turms nach `TargetModeIdx = 1,`.
4. **Prüfen · 12 Minuten.** Spielt eure Arbeitskopie. Vergleicht den ersten Treffer, die Abstände und den Wegfortschritt mit dem ersten Versuch. Karte, Turmplatz, Gegnerzahl und Startintervall bleiben für diesen Vergleich gleich. Falls eure Vorhersage scheitert, vergleicht eure Änderung mit der vorbereiteten CLOSEST-Datei.
5. **Vorführen · 8 Minuten.** Eine Person erklärt, welchen Straßenabschnitt der Turm bewachen soll. Die andere sagt das Ziel voraus. Zeigt den ersten Treffer und die passende Zeile im Output. Tauscht die Rollen. Wo würdet ihr für denselben Turm wieder FIRST wählen?

## So prüft ihr eure Erklärung

Beide Gegner müssen beim Schuss innerhalb der Reichweite von 29 Studs stehen. Ein Stud ist die Längeneinheit in Roblox. FIRST wählt unter den erreichbaren Gegnern den mit dem größten Wegfortschritt. CLOSEST wählt den mit dem kleinsten Abstand zum Turm. Die beiden Regeln sind im Spiel vorhanden. Mit Codex ändert ihr den Startmodus dieses Turmtyps.

| Studio-Durchlauf am 4. Dezember 2026 | Abstand Gegner 1 / 2 | Wegfortschritt Gegner 1 / 2 | Erster Treffer |
| --- | --- | --- | --- |
| FIRST | 17,8 / 11,2 Studs | 27,0 / 15,3 Studs | Gegner 1 |
| CLOSEST | 17,8 / 11,2 Studs | 27,0 / 15,3 Studs | Gegner 2 |

Die Messwerte stammen aus zwei echten Spielstarts. Die Positionen beim Schuss können zwischen Durchläufen leicht variieren. Prüft anhand eurer Zahlen, dass Gegner 1 weiter vorn und Gegner 2 näher am Turm war.

**Transferaufgabe:** Verschiebt den Turm entlang der Straße so, dass beim ersten Schuss der vordere Gegner auch der nähere ist. Im Übungsskript bestimmt `Vector3.new(-53, 0, -23)` den Turmplatz. Ändert nur den ersten Wert, erzeugt beide Kopien in einem neuen Ordner und testet eure Vorhersage. Die Aufgabe ist gelöst, wenn beide Gegner in Reichweite sind, beide Regeln denselben Gegner treffen und ihr die Entscheidung mit den zwei Messgrößen erklären könnt.
