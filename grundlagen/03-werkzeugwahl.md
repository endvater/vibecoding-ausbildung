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

## GLM und Kimi

GLM (Z.ai, früher Zhipu) und Kimi (Moonshot AI) sind Modelle aus China. Beide Anbieter verkaufen Abonnements zum Programmieren, deren Modelle in anderen Werkzeugen laufen, zum Beispiel in Claude Code, Codex, OpenCode oder Cline.

| | GLM (Z.ai) | Kimi (Moonshot AI) |
| --- | --- | --- |
| Alter | Die Bedingungen nennen kein festes Mindestalter; Minderjährige sollen sie mit den Eltern lesen. Die Datenschutzerklärung sagt, der Dienst richte sich nicht an unter 18-Jährige. | Entwicklerplattform: ab 18 oder dem Mindestalter des Landes, Minderjährige nur mit Zustimmung der Eltern. Laut Datenschutzerklärung nicht für unter 13-Jährige. |
| Geteilte Konten | im Coding Plan verboten | verboten |
| Vertragspartner | Gesellschaft in Singapur, Recht von Singapur | Gesellschaft in Singapur für die Entwicklerplattform |
| Daten | Verarbeitung „in der Regel“ in Singapur; EU und DSGVO werden nicht erwähnt | Speicherort nicht genannt; DSGVO erwähnt, Vertreter in der EU benannt |
| Training | Eingaben von Privatnutzern dürfen zur Verbesserung der Dienste genutzt werden; ein Widerspruch ist nicht beschrieben | Eingaben werden zum Training genutzt; Widerspruch per E-Mail möglich |
| Preis | Coding Plan ab 18 US-Dollar im Monat | Kimi Code ab 19 US-Dollar im Monat |
| Quellen | [Terms](https://docs.z.ai/legal-agreement/terms-of-use), 14. April 2026; [Privacy](https://docs.z.ai/legal-agreement/privacy-policy), 29. September 2025; [Coding Plan](https://docs.z.ai/devpack/usage-policy) | [Terms](https://platform.kimi.ai/docs/agreement/modeluse), 30. Juli 2026; [Privacy](https://platform.kimi.ai/docs/agreement/userprivacy), 25. November 2026; [Kimi Code](https://www.kimi.com/code/docs/en/) |

**Einordnung:** Beide gehören für diesen Plan zu den Werkzeugen, die nur der Erwachsene bedient. Bei GLM ist die Altersregel widersprüchlich, bei Kimi gilt für die Entwicklerplattform 18 Jahre. Dazu kommt, dass Eingaben zum Training verwendet werden können. Persönliche Angaben gehören hier erst recht nicht in einen Prompt.

**Unklar:** Für die internationale Chat-Seite von Kimi war nur eine Fassung der Bedingungen von Januar 2024 abrufbar. Die Fassungen für das chinesische Festland sind strenger; dort dürfen unter 18-Jährige bei GLM keine bezahlten Dienste nutzen.

**Offene Gewichte:** Von beiden gibt es Modelle unter freier Lizenz ([GLM-5](https://hf.co/zai-org/GLM-5), [Kimi-K2.5](https://hf.co/moonshotai/Kimi-K2.5)). Sie haben mehrere hundert Milliarden Parameter und brauchen einen Server mit mehreren Grafikkarten. Für Schule und Familie ist das kein Weg.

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

## Ollama auf einem gemieteten Server

Wer keinen starken Rechner hat, kann Ollama auf einem gemieteten Server betreiben. Stand der Preise: 4. Dezember 2026, von den Seiten der Anbieter, meist ohne Mehrwertsteuer.

**Ein gewöhnlicher VPS reicht nicht.** Die VPS-Tarife von Hostinger haben keine Grafikkarte; Hostinger nennt sie selbst „CPU-based compute“. Der größte Tarif (KVM 8, 8 Kerne, 32 GB Arbeitsspeicher) kostet 21,99 Euro im Monat bei 24 Monaten Laufzeit, danach 49,99 Euro. Ollama rät davon ab, Modelle auf der CPU laufen zu lassen. Hostinger hat ein kleines Modell (Llama 3.1 mit 8 Milliarden Parametern) gemessen: 8 Token je Sekunde auf der CPU, 23 mit Grafikkarte. Ein Coding-Modell mit 64.000 Token Kontext ist deutlich größer und entsprechend langsamer. Für einen Agenten ist das zu wenig.

**Mit Grafikkarte geht es, stundenweise gemietet.**

| Anbieter | Grafikkarte | Preis | Abrechnung | Quelle |
| --- | --- | --- | --- | --- |
| Hostinger GPU | RTX 4090, 24 GB | ab 0,42 US-Dollar je Stunde | je angefangene Stunde, auch im Leerlauf, solange die Instanz besteht; Standort nicht genannt | [GPU Hosting](https://www.hostinger.com/gpu-hosting) |
| RunPod | RTX A5000, 24 GB; A40, 48 GB | 0,27 und 0,59 US-Dollar je Stunde | je Sekunde; Standort auf der Preisseite nicht genannt | [Pricing](https://www.runpod.io/pricing) |
| Verda (früher DataCrunch) | RTX PRO 4500, 32 GB; RTX A6000, 48 GB | 1,00 und 0,94 US-Dollar je Stunde | nicht angegeben | [Pricing](https://verda.com/pricing) |
| Scaleway | L4, 24 GB | 0,79 Euro je Stunde | je Minute | Preisseite nicht abrufbar; Angabe aus einem Suchtreffer, nicht bestätigt |
| Hetzner GEX45 | RTX PRO 4000, 24 GB | 214 Euro im Monat, einmalig 209 Euro | Monatsvertrag; Standort Helsinki | [GPU-Server](https://www.hetzner.com/dedicated-rootserver/matrix-gpu/) |

Rechenbeispiel (eigene Rechnung): Zwei Einheiten zu 90 Minuten je Woche sind etwa 13 Stunden im Monat. Bei 0,42 bis 1,00 US-Dollar je Stunde sind das rund 5 bis 13 US-Dollar im Monat, wenn der Server nach jeder Einheit gelöscht wird. Dazu kommen Speicher und die Zeit zum Einrichten. Ein dauerhaft gemieteter Server wie bei Hetzner lohnt sich für einen Kurs nicht.

Eine Karte mit 24 GB ist für ein Modell, das etwa 23 GB braucht, knapp. Sicherer sind 32 oder 48 GB.

**Was dagegen spricht:**

- **Altersregel.** Hostinger verlangt 18 Jahre, Ollama ebenfalls, RunPod die Geschäftsfähigkeit. Den Server mietet und betreibt ein Erwachsener.
- **Aufwand.** Vor jeder Einheit Server starten, Modell laden, Verbindung herstellen, danach löschen. Das kostet Unterrichtszeit und setzt Erfahrung mit Linux voraus.
- **Sicherheit.** Die Schnittstelle von Ollama hat keine Anmeldung. Im Auslieferungszustand hört sie nur auf dem eigenen Rechner. Wer sie für das Netz öffnet, öffnet sie für alle. Eine Anleitung von Hostinger bindet Ollama ohne Warnung an alle Netzadressen, und bei der Ollama-Vorlage von Hostinger legt der erste Besucher der Weboberfläche das Konto an. Der Zugang gehört deshalb hinter einen SSH-Tunnel oder ein VPN, und der Port 11434 bleibt in der Firewall zu.
- **Datenschutz.** Die Eingaben liegen wieder bei einem Dritten. Der Vorteil des lokalen Modells entfällt. Nur Hetzner und Scaleway sitzen in der EU; bei den anderen ist der Standort der Rechner nicht geprüft.
- **Qualität.** Das Modell bleibt schwächer als die großen Dienste.

**Ollama Cloud** ist die einfachere Variante: Ollama betreibt die Modelle selbst. Es braucht ein Ollama-Konto. Der Einstieg kostet nichts im Monat und wird nach Verbrauch abgerechnet, „Pro“ kostet 20 US-Dollar im Monat ([Preise](https://ollama.com/pricing)). Wegen der Altersregel von Ollama ist das ein Weg für den Erwachsenen.

**Einschätzung:** Für den Kurs ist ein gemieteter Server kein Ersatz für Codex. Er ist günstig, aber aufwendig, und er löst die Altersfrage nicht. Als Experiment für Erwachsene, die offene Modelle kennenlernen wollen, ist er gut geeignet.

## Roblox

| Thema | Regel | Quelle |
| --- | --- | --- |
| Assistant in Roblox Studio | Die Anleitung nennt keine Altersgrenze. Der Chatverlauf wird in der Cloud gespeichert. Ob es an anderer Stelle eine Altersregel gibt, ist nicht geprüft. | [Assistant Guide](https://create.roblox.com/docs/assistant/guide) |
| MCP-Server in Studio | eingebaut, läuft lokal. Roblox rät, nur Clients zu verbinden, denen man vertraut. | [Studio MCP](https://create.roblox.com/docs/studio/mcp) |
| Gemeinsames Bauen (Team Create) | mit anderen nur nach Altersprüfung; unter 13 mit Zustimmung der Eltern. Allein bauen geht ohne. | [Collaboration](https://create.roblox.com/docs/projects/collaboration) |
| Auszahlung von Robux (DevEx) | ab 13 Jahren, dazu 30.000 verdiente Robux und Steuerformulare | [Developer Exchange](https://create.roblox.com/docs/production/monetization/developer-exchange) |
| Mindestalter für ein Konto | Die Nutzungsbedingungen ließen sich nicht abrufen. Die lesbaren Seiten nennen kein Mindestalter und beschreiben „Roblox Kids“ für 5 bis 8 Jahre. | [Roblox Kids und Select](https://about.roblox.com/newsroom/2026/05/what-families-should-know-roblox-kids-select) |

## Konten werden nicht geteilt

OpenAI, Anthropic, GitHub, Mistral, Z.ai und Moonshot verbieten in ihren Bedingungen, ein Konto anderen zu überlassen. Ein Kind allein an das Konto eines Erwachsenen zu setzen, ist deshalb kein Ausweg. Bei einem Dienst ab 18 bedient der Erwachsene den Agenten selbst.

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

- Preise und Kontingente der KI-Dienste; die Serverpreise oben sind Listenpreise eines Tages
- Standorte der Rechner bei Hostinger GPU, RunPod und Verda
- ob ein gemieteter Server mit Ollama und einem Agenten für Roblox in der Praxis taugt
- Verträge für Schulen und Unternehmen
- die deutschsprachigen Fassungen der Bedingungen
- die Nutzungsbedingungen von Roblox
- ob lokale Modelle für Luau gut genug sind
- weitere Agenten, die hier nicht genannt sind
