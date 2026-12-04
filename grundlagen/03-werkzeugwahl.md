# Werkzeugwahl

Welcher KI-Agent darf mit Kindern benutzt werden? Dieses Kapitel ordnet die gängigen Werkzeuge nach den Altersregeln ihrer Anbieter und empfiehlt einen Startpunkt.

Stand: 4. Dezember 2026. Alle Angaben stammen aus den verlinkten Seiten der Anbieter. Sie ändern sich. Geprüft sind die Bedingungen für Privatpersonen, nicht Verträge für Schulen oder Unternehmen. Diese Übersicht ist keine Rechtsberatung.

## Empfehlung

**Startpunkt für Kinder von 13 bis 17 Jahren: OpenAI Codex**, zusammen mit GitHub und Roblox Studio.

Gründe:

- OpenAI lässt Konten ab 13 Jahren zu, unter 18 mit Erlaubnis der Eltern.
- Codex ist laut OpenAI in allen ChatGPT-Tarifen enthalten, auch im kostenlosen. Codex Cloud gehört nicht zum kostenlosen Tarif und nicht zu „Go“.
- Eltern können ihr Konto mit dem des Kindes verknüpfen. In dieser Elternkontrolle gibt es eigene Schalter für Codex, zum Beispiel für den Netzwerkzugang, und Ruhezeiten.
- Roblox Studio bringt einen eingebauten MCP-Server mit. Darüber kann ein Agent Studio direkt bedienen. Roblox nennt Codex CLI als unterstützten Client.

Einschränkungen dieser Empfehlung:

- OpenAI nennt Codex in den Nutzungsbedingungen nicht eigens. Eine Seite, die Codex für Jugendliche ausdrücklich erlaubt oder ausschließt, wurde nicht gefunden.
- Einige Sicherheitsmeldungen an Eltern gibt es laut OpenAI in Codex nicht. Die wöchentliche Durchsicht durch einen Erwachsenen bleibt nötig.
- Die Schalter für Codex stehen in der Elternkontrolle standardmäßig auf „an“. Eltern sollten sie bewusst setzen.
- In Deutschland können Kinder erst ab 16 Jahren selbst in die Verarbeitung ihrer Daten einwilligen. Darunter müssen die Eltern zustimmen. Das passt zur Regel von OpenAI, ersetzt aber nicht das Lesen der Bedingungen.

**Für Kinder unter 13 Jahren** gibt es kein Konto bei einem der geprüften KI-Dienste. Der Erwachsene bedient den Agenten auf seinem eigenen Konto, das Kind sagt an. So lassen sich die Stufen 1 bis 3 durchlaufen.

## Die Werkzeuge nach Altersregel

### Ab 13 Jahren mit eigenem Konto

| Werkzeug | Regel des Anbieters | Quelle |
| --- | --- | --- |
| ChatGPT und Codex (OpenAI) | ab 13 oder dem höheren Landesalter; unter 18 mit Erlaubnis der Eltern | [Nutzungsbedingungen](https://openai.com/policies/eu-terms-of-use/), 16. Januar 2026; [Codex in den Tarifen](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan); [Elternkontrolle](https://help.openai.com/en/articles/12315553-managing-parental-controls-in-chatgpt) |
| GitHub, auch GitHub Copilot | ab 13; ein höheres Landesalter geht vor. Für Copilot wurde keine eigene Altersregel gefunden. | [Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service), 27. April 2026 |
| Devin, auch Devin Desktop (früher Windsurf) | ab 13; eine Erlaubnis der Eltern verlangt der Text nicht ausdrücklich | [Platform Terms von Cognition](https://cognition.com/legal/platform-terms-of-service), 16. November 2026 |
| Replit, auch Replit Agent | ab 13; unter 18 mit Erlaubnis der Eltern | [Terms of Service](https://replit.com/terms-of-service), 3. August 2026 |
| Mistral (Le Chat und weitere Produkte) | ab 13; für Minderjährige mit Erlaubnis der Eltern, wo das Recht sie verlangt | [Bedingungen für Verbraucher in der EU](https://legal.mistral.ai/terms/eu-consumers-terms-of-service), 8. Oktober 2026 |
| Gemini-App (Google) | ab 13 oder dem Landesalter. In Deutschland darf man ein Google-Konto erst ab 16 selbst verwalten; darunter geht es nur als beaufsichtigtes Konto. | [Gemini-Hilfe](https://support.google.com/gemini/answer/13278668), [Altersangaben für Google-Konten](https://support.google.com/accounts/answer/1350409) |

Devin ist ein Agent, der weitgehend selbstständig in der Cloud arbeitet. Das Kind sieht dabei weniger, was geschieht, als bei einem Agenten auf dem eigenen Rechner. Für die Stufen 2 und 3, in denen es um Beauftragen und Prüfen in kleinen Schritten geht, ist das ein Nachteil. Preise wurden hier nicht geprüft.

### Erst ab 18 Jahren

| Werkzeug | Regel des Anbieters | Quelle |
| --- | --- | --- |
| Claude, auch Claude Code | ab 18 | [Consumer Terms](https://www.anthropic.com/legal/consumer-terms), 8. Oktober 2025 |
| Google Antigravity | unter 18 nicht verfügbar | [FAQ](https://antigravity.google/docs/faq/) |
| Cursor | ab 18 oder Volljährigkeit, falls höher | [Terms of Service](https://cursor.com/terms-of-service), 3. September 2026 |
| Gemini API und Google AI Studio | ab 18. Die Bedingungen schließen außerdem Anwendungen aus, die sich an unter 18-Jährige richten. Ein API-Schlüssel für Schüler scheidet damit aus. | [Gemini API Terms](https://aistudio.google.com/docs/terms), 23. März 2026 |
| Gemini CLI | keine eigene Regel; es gilt die Regel der Anmeldung (Google-Konto oder API-Schlüssel) | [Hinweise im Repository](https://github.com/google-gemini/gemini-cli/blob/main/docs/resources/tos-privacy.md) |
| Ollama | ab 18, siehe nächster Abschnitt | [Terms](https://ollama.com/terms), August 2026 |

Diese Werkzeuge bedient nur der Erwachsene. Das Kind sagt an und liest mit.

## Lokale Modelle: Ollama und LM Studio

Ein lokales Modell läuft auf dem eigenen Rechner. Die Eingaben verlassen ihn nicht, und es braucht kein Konto bei einem KI-Dienst. Das klingt nach der idealen Lösung für Kinder und Schulen. Es gibt drei Haken.

**Altersregel.** Die Bedingungen von Ollama verlangen 18 Jahre für „our services“. Ob das auch für das frei lizenzierte Programm auf dem eigenen Rechner gilt, sagt Ollama nicht. Die vorsichtige Lesart: Ein Erwachsener installiert und betreibt Ollama, Kinder bekommen kein Konto bei ollama.com und keine Cloud-Modelle. Mit der Einstellung `OLLAMA_NO_CLOUD=1` bleibt Ollama lokal. Die Bedingungen von LM Studio enthalten keine Altersklausel.

**Rechner.** Agenten brauchen laut Ollama mindestens 64.000 Token Kontext. Für das Modell `glm-4.7-flash` nennt Ollama dafür etwa 23 GB Grafikspeicher. Die empfohlenen Modelle (`qwen3-coder`, `gpt-oss:20b`, `glm-4.7-flash`) sind 14 bis 19 GB groß. Ein gewöhnlicher Schul- oder Familienrechner reicht dafür meist nicht.

**Qualität.** Lokale Modelle dieser Größe sind schwächer als die großen Dienste. Wie gut sie Luau für Roblox schreiben, ist für diesen Plan nicht getestet.

Agenten, die mit einem lokalen Modell arbeiten können:

| Agent | Lizenz | Hinweis |
| --- | --- | --- |
| Codex CLI mit `codex --oss` | Apache-2.0 | läuft gegen Ollama oder LM Studio. Dass es dann ohne OpenAI-Konto geht, sagt OpenAI nicht ausdrücklich. [Doku](https://docs.ollama.com/integrations/codex) |
| OpenCode | MIT | Ollama-Modelle ohne Kontoverbindung. [Doku](https://docs.ollama.com/integrations/opencode) |
| Aider | Apache-2.0 | braucht für Ollama keinen Schlüssel. [Doku](https://aider.chat/docs/llms/ollama.html) |
| Goose | Apache-2.0 | das Modell muss Werkzeugaufrufe beherrschen. [Doku](https://goose-docs.ai/docs/getting-started/providers) |
| Cline, Continue | Apache-2.0 | Erweiterungen für den Editor. [Cline](https://docs.cline.bot/running-models-locally/ollama), [Continue](https://docs.continue.dev/customize/model-providers/top-level/ollama) |

Der lokale Weg lohnt sich, wenn ein starker Rechner vorhanden ist, wenn eine Schule keine Cloud-Dienste freigibt oder wenn Kinder unter 13 selbst tippen sollen und ein Erwachsener die Anlage betreibt. Wer mit Codex beginnt, kann später mit `codex --oss` auf ein lokales Modell wechseln, ohne das Werkzeug zu wechseln.

## Roblox

| Thema | Regel | Quelle |
| --- | --- | --- |
| Assistant in Roblox Studio | Die Anleitung nennt keine Altersgrenze. Der Chatverlauf wird in der Cloud gespeichert. Ob es an anderer Stelle eine Altersregel gibt, ist nicht geprüft. | [Assistant Guide](https://create.roblox.com/docs/assistant/guide) |
| MCP-Server in Studio | eingebaut, läuft lokal. Roblox rät, nur Clients zu verbinden, denen man vertraut. | [Studio MCP](https://create.roblox.com/docs/studio/mcp) |
| Gemeinsames Bauen (Team Create) | mit anderen nur nach Altersprüfung; unter 13 mit Zustimmung der Eltern. Allein bauen geht ohne. | [Collaboration](https://create.roblox.com/docs/projects/collaboration) |
| Auszahlung von Robux (DevEx) | ab 13 Jahren, dazu 30.000 verdiente Robux und Steuerformulare | [Developer Exchange](https://create.roblox.com/docs/production/monetization/developer-exchange) |
| Mindestalter für ein Konto | Die Nutzungsbedingungen ließen sich nicht abrufen. Die lesbaren Seiten nennen kein Mindestalter und beschreiben „Roblox Kids“ für 5 bis 8 Jahre. | [Roblox Kids und Select](https://about.roblox.com/newsroom/2026/05/what-families-should-know-roblox-kids-select) |

## Konten werden nicht geteilt

OpenAI, Anthropic, GitHub und Mistral verbieten in ihren Bedingungen, ein Konto anderen zu überlassen. Ein Kind allein an das Konto eines Erwachsenen zu setzen, ist deshalb kein Ausweg. Bei einem Dienst ab 18 bedient der Erwachsene den Agenten selbst.

## Was das für die Stufen heißt

| Stufe | Unter 13 | 13 bis 17 |
| --- | --- | --- |
| 1 Entdecken | Roblox Studio mit Elternkontrolle, kein Agent nötig | ebenso |
| 2 Beauftragen, 3 Prüfen | Erwachsener bedient den Agenten, Kind sagt an | eigenes Konto bei Codex mit Erlaubnis der Eltern |
| 4 Sichern | nicht möglich: kein GitHub-Konto. Git lokal üben oder warten. | eigenes GitHub-Konto |
| 5 Zusammenarbeiten | wie Stufe 4 | GitHub; Team Create nach Altersprüfung |
| 6 Gestalten | wie Stufe 2 | wie Stufe 2 |
| 7 Veröffentlichen | Erwachsener veröffentlicht | Erwachsener gibt frei; Auszahlung frühestens ab 13 |

## Im Lerntagebuch

Der Autorenname nennt den Agenten, mit dem gearbeitet wurde. Hat ein Erwachsener den Agenten bedient, weil der Dienst erst ab 18 erlaubt ist, steht das im Eintrag.

## Nicht geprüft

- Preise und Kontingente der Dienste
- Verträge für Schulen und Unternehmen
- die deutschsprachigen Fassungen der Bedingungen
- die Nutzungsbedingungen von Roblox
- ob lokale Modelle für Luau gut genug sind
- weitere Agenten, die hier nicht genannt sind
