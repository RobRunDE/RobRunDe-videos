# Feedback & Learnings – Was wenn?

(Betreiber-Feedback und Statistik-Learnings, neueste oben.)

- 01.12.2026: Produktionslauf 09:38 lief nur ~2 Min. ohne Videos (vermutlich ELEVENLABS_API_KEY fehlt in der Umgebung der geplanten Aufgaben). 002 manuell nachproduziert für 18:37.
- 08.12.2026: Betreiber: Vertonung ab sofort über den ElevenLabs-Connector statt über ELEVENLABS_API_KEY (pipeline/tts_connector.py, CLAUDE.md Schritt 3).
- 08.12.2026: ElevenLabs-Connector hängt an einem FREE-Konto (10.000 Credits/Monat, Reset ~03.01.2027) – nicht am Creator-Konto. Reicht nur für ~5 Videos/Monat. Betreiber informiert.
- 08.12.2026: Buffer braucht jetzt upload_asset (Video-ID) statt Raw-Link direkt im Post.
- 08.12.2026 (abends): Betreiber hat den ElevenLabs-Connector mit dem Creator-Abo neu verbunden (138.738 Credits/Monat, geprüft per account_get_usage). Free-Konto-Hinweis von oben erledigt.
