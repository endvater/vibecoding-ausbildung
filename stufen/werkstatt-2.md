# Mission 2 – Was passiert beim zweiten Mal?

Gib deine Szene aus [Mission 1](werkstatt-1.md) jemand anderem. Bitte die Person, sie zweimal kurz hintereinander auszulösen. Was soll die Welt beim zweiten Versuch tun? Die Antwort ist eine Gestaltungsentscheidung. Bei einer Lichtshow könnte der zweite Impuls das Licht verlängern. Bei einem Rätsel möchtest du vielleicht verhindern, dass derselbe Hinweis zweimal Punkte bringt.

[Werkstattvideo ansehen (48 Sekunden)](../material/videos/werkstatt-2/werkstatt-2.mp4) · [Deutsche Untertitel](../material/videos/werkstatt-2/werkstatt-2.de.vtt) · [Sprechertext](../material/videos/werkstatt-2/sprechertext.txt)

## Finde heraus, was deine Regel bedeutet

1. **Sag das Ergebnis voraus.** Probiere einen einzelnen und einen doppelten Auslöser. Schreibe auf, was tatsächlich passiert. Im Startskript verwirft die Zeile `if aktiv then return end` einen weiteren Impuls, solange das Feld leuchtet.
2. **Mach aus deinem Wunsch einen Auftrag.** Für eine Bühne mit fünf Sekunden Leuchtdauer: „Wenn ich nach drei Sekunden noch einmal auslöse, soll das Licht ab da fünf weitere Sekunden leuchten. Beim einmaligen Auslösen soll es wie bisher funktionieren.“ Wenn dein Projekt anders funktioniert, gib Codex zwei Beispiele mit den passenden Zeiten oder Aktionen.
3. **Lies die Lösung mit Codex.** Frage: „Was passiert mit dem Ausschalten, das der erste Impuls schon geplant hat?“ Lass dir die verantwortliche Stelle zeigen. Übertrage die Änderung in deine Studio-Arbeitskopie.
4. **Versuche, deine Regel zu widerlegen.** Löse die Bühnenszene bei Sekunde null und drei aus. Bei Sekunde sechs muss das Licht noch an sein, kurz nach Sekunde acht wieder aus. Teste anschließend einen einzelnen Impuls. Übertrage diese Gegenprobe auf deine eigene Regel.
5. **Überarbeite mit Belegen.** Geht das Licht schon bei Sekunde fünf aus, gib Codex genau diese Beobachtung. Hebe den ersten Versuch auf. Zeige deinem Team beide Fassungen und lass es entscheiden, welcher Test den Unterschied sichtbar macht.

## Den Studio-Vergleich selbst abspielen

Öffne die [Studio-Testdatei](../material/werkstatt/Lichtvergleich.rbxlx) in Roblox Studio und drücke F5. Links läuft die alte Regel mit fünf Sekunden Leuchtdauer, rechts die [mit Codex geänderte Fassung](../material/werkstatt/Licht-verlaengern.server.luau). Der Test löst auf beiden Seiten automatisch denselben Code aus wie die Lichtaktion. Im ersten Durchlauf kommen die Impulse bei Sekunde null und drei, im zweiten nur bei Sekunde null.

Im Studio-Test war bei Sekunde sechs links das Licht aus und rechts an. Kurz nach Sekunde acht waren beide Felder dunkel. Bei einem einzelnen Impuls gingen beide nach fünf Sekunden aus. Unter **Output** findest du die fünf Prüfpunkte, wenn du nach `WERKLICHT` suchst.

**Dein Nachweis:** Eine andere Person kann den Fehler oder die alte Regel wiederholen, deine Änderung erklären und die Gegenprobe durchführen.

Wer stattdessen eine Auswahl zwischen zwei erreichbaren Objekten untersuchen möchte, findet einen getesteten [Studio-Versuch zur Zielauswahl bei Türmen](mission-2-zielauswahl.md).
