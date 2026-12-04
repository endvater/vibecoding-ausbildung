# Tower-Defense-Beispiel zu Mission 1 – Hat dein Mitspieler Zeit für seinen ersten Turm?

Dieses Beispiel gehört zur [offenen Werkstattmission 1](werkstatt-1.md).

Du gestaltest die erste Gegnerwelle. Deine Partnerin spielt zum ersten Mal. Kann sie erkennen, woher die Gegner kommen, einen Turm wählen und sehen, was er bewirkt? Finde mit ihr heraus, welchen Abstand die Gegner dafür brauchen.

## Schulungsvideo

Schau beim Setzen des ersten Turms auf den Straßenrand. Wie viele Gegner sind in jeder Fassung schon unterwegs?

[Video ansehen (59 Sekunden)](../material/videos/mission-1/mission-1.mp4) · [Deutsche Untertitel (WebVTT)](../material/videos/mission-1/mission-1.de.vtt) · [Sprechertext lesen](../material/videos/mission-1/sprechertext.txt)

## Vorbereitung für die Lehrkraft

Als Pilot sind 45 Minuten pro Zweierteam angesetzt. Eine Person spielt, eine beobachtet. Beide können sich einen Rechner teilen. Prüfe vorab die [Startcheckliste](../material/checkliste-start.md) und den zugelassenen Codex-Zugang. Öffne eine Arbeitskopie des [Spielprojekts am verwendeten Stand](https://github.com/Bommel130/cyber_td/tree/bab321e). Öffne darin die Place-Datei `roblox-studio/CyberpunkTDX_Demo.rbxlx` in Roblox Studio. Starte den Studio-Spieltest mit F5. Wähle im Spiel für beide Durchläufe **Neon Skyway** und **Normal**, dann **Deploy Solo**. Lass die Spielgeschwindigkeit auf **1×**. Drücke **Start Wave 1**, wähle den Chrono Runner aus und platziere ihn neben der Straße. Prüfe, ob ihr die Gegner am Eintrittspunkt gut zählen könnt.

Codex arbeitet in der lokalen Projektkopie. Der Quelltext für die Wellen liegt unter `roblox-studio/src/ReplicatedStorage/Shared/WaveData.luau`. Für diesen Pilot genügt ein manueller Transfer: Beende den Spieltest, öffne in Studio unter ReplicatedStorage → Shared das Modul WaveData und übertrage die geänderte Zahl aus der Quelldatei. Speichere die Variante als eigene Place-Datei. Spiele Original und Variante vor der Stunde einmal an. Halte den Originalstand für den Vergleich bereit.

## Eure Spielrunde

1. **Spielen und beobachten · 8 Minuten.** Spielt Welle 1. Die beobachtende Person zählt, wie viele Gegner schon auf dem Weg sind, wenn der erste Turm steht. Fragt danach: „An welcher Stelle hättest du gern mehr oder weniger Zeit gehabt?“ Haltet die Antwort wörtlich fest.
2. **Eine Vorhersage wagen · 5 Minuten.** In der ersten Welle kommen neun Gegner desselben Typs. Zwischen zwei Starts liegen laut Quelldatei 0,72 Sekunden. Was würdet ihr beim Spielen bemerken, wenn ihr den Abstand verdoppelt? Würde sich auch ein einzelner Gegner langsamer bewegen?
3. **Codex beauftragen · 10 Minuten.** Entscheidet selbst, welchen Abstand ihr ausprobieren wollt. Formuliert euren Wunsch: „In STREET BREACH möchten wir …, weil unser Mitspieler … . Ändere das Startintervall und zeige uns die geänderte Zeile.“ Vergleicht vorher und nachher. Anzahl und Gegnertyp sollen gleich bleiben. Übertragt die Änderung wie oben beschrieben.
4. **Gegenprobe · 12 Minuten.** Spielt auf derselben Karte mit derselben Turmposition. Messt in beiden Fassungen die Zeit vom Auftauchen des ersten bis zum Auftauchen des neunten Gegners. Bei neun Gegnern liegen acht Abstände dazwischen. Die ursprüngliche Einstellung lässt rund 5,8 Sekunden erwarten. Passt eure Beobachtung zur Vorhersage? Tauscht die Rollen und entscheidet nach beiden Versuchen, welche Variante ihr behalten wollt.
5. **Vorführung · 10 Minuten.** Öffnet beide Stände. Euer Gast spielt und beschreibt den Unterschied. Zeigt die konkrete Änderung und erklärt: „Unser Problem war … . Wir vermuteten … . Im Vergleich sahen wir … . Deshalb haben wir … gewählt.“ Auch die Rückkehr zum Original ist eine begründete Designentscheidung.

## Vergleichswerte aus Roblox Studio

Im technischen Spieltest am 4. Dezember 2026 erschienen auf Neon Skyway bei normaler Spielgeschwindigkeit jeweils neun Gegner. Vom ersten bis zum neunten maß der Spielclient 5,87 Sekunden bei einem Startabstand von 0,72 Sekunden und 11,60 Sekunden bei 1,44 Sekunden. In beiden Durchläufen wurde derselbe Chrono Runner rund eine Sekunde nach Wellenstart am selben Ort platziert. Im Original war der zweite Gegner dann schon erschienen, in der Variante erst der erste. Beim Stoppen von Hand können die Zeiten etwas abweichen.

## Was die Lehrkraft festhält

| Beobachtung | Eintrag |
| --- | --- |
| Welches Problem hat die spielende Person tatsächlich beschrieben? | Wortlaut |
| Was sagte das Team vor dem Test voraus? | Vorhersage |
| Wie lange dauerte die Gegnerfolge? | Original / Variante in Sekunden |
| Konnte das Team Startabstand und Laufgeschwindigkeit anhand des Spiels unterscheiden? | Gezeigtes Beispiel und benötigte Hilfe |
| Welche Fassung wählte das Team und warum? | Entscheidung in eigenen Worten |

**Transfer nach vier Wochen:** Eine andere Welle soll mit derselben Gegnerzahl in dichterer Folge starten. Das Team findet die passende Stelle, ändert sie mit Codex und zeigt am Spiel, dass die erste Welle ihr ursprüngliches Verhalten behält. Bewertet einzeln, ob die neue Regel funktioniert, die Entscheidung verständlich erklärt wird und die Gegenprobe gelingt.

**Weiter mit [Mission 2 – Welchen Gegner trifft dein Turm zuerst?](mission-2-zielauswahl.md)**
