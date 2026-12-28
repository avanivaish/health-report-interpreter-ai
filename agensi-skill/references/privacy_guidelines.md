# Privacy

- Obtain explicit consent and authorization for third-party reports before processing.
- Local extraction only by default. No external API, telemetry, persistent storage or report logging in these scripts.
- The host agent must also avoid transmitting or retaining report contents without authorization; scripts cannot enforce host behavior.
- Do not include names, identifiers or unrelated report text in summaries.
- Do not use real patient data in tests or examples. Use synthetic fixtures.
- In-memory processing reduces disk persistence but does not guarantee secure deletion or host privacy.
