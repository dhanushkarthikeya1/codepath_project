# Model Card: VibeFinder Applied 1.0

## System and task

VibeFinder Applied is a local, rule-based music recommendation system. It maps a short request to supported genre, mood, and energy preferences, ranks tracks from a small catalog, and shows evidence for each recommendation. It is an educational prototype, not a production streaming service.

## Base project

The system extends **VibeFinder: Music Recommender Simulation** (Module 3), which ranked CSV tracks from an explicit listener profile. This version adds natural-language preference extraction, input guardrails, evidence-linked output, and automated reliability checks.

## Data and method

The catalog has 18 illustrative records with genre, mood, energy, tempo, valence, danceability, and acousticness. The ranker currently uses genre, mood, and energy. It awards 2 points for a genre match, 1 point for a mood match, and up to 1 point for energy similarity calculated as `1 - abs(track_energy - target_energy)`. The parser uses a documented synonym map and fixed energy targets (0.85 for high-energy cues and 0.30 for low-energy cues). Returned song IDs let a reviewer trace each result to its catalog record.

## Intended use and non-intended use

Use it to demonstrate preference parsing, retrieval, scoring, and explainability with a small catalog. Do not use it to make consequential decisions, infer personal traits, or claim to represent a real listener population. It does not access streaming services or learn from listening history.

## Evaluation and reliability

The automated suite checks eight cases, including catalog integrity, phrase parsing, ranking behavior, reason output, and safe handling of empty or unsupported requests. The current run passed 8/8. Example CLI interactions and a structured human-review checklist are in `README.md` and `docs/evaluation.md`. These checks establish expected behavior for the tested cases; they do not measure real-world recommendation quality or fairness.

## Responsible AI reflection

An AI coding assistant helped draft the modular parser, ranker, command-line interface, documentation, and reliability checks. The design retained the suggestion to make supported phrases explicit and include score reasons, because a reviewer can inspect how an output was produced. We chose not to add a cloud language model or make claims that the system understands arbitrary requests; that keeps execution reproducible and avoids sending user requests to an external service, at the cost of limited language coverage.

A suggestion that would be revised in a future version is treating a phrase match as if it captures the listener's full intent. The current parser cannot reliably handle negation (for example, “not upbeat”), mixed preferences, slang outside its phrase list, or ambiguous terms. The fixed weights can overvalue a genre match, the catalog is small and synthetic, and the available test suite checks software behavior rather than listening satisfaction. Human review and broader, consent-based evaluation would be needed before making stronger claims.

## Limitations and risks

- The explicit vocabulary misses many valid requests and can misread ambiguous phrases.
- The fixed scoring weights reflect design choices, not learned listener preferences.
- Synthetic data and uneven genre coverage can create narrow or repetitive results.
- Explanations describe the implemented scoring rules; they do not establish that a song is objectively suitable.
- Automated tests cover a small set of cases and do not evaluate cultural bias, accessibility, or long-term user outcomes.

## Future work

1. Add a larger, licensed catalog with documented feature definitions.
2. Add opt-in user feedback and evaluate ranking quality against human judgments.
3. Expand language coverage while preserving clear handling for uncertainty and unsupported requests.
