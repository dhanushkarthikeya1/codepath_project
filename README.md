# VibeFinder Applied

VibeFinder Applied turns a short music request into ranked, explainable track recommendations. It parses supported genre, mood, and energy phrases, retrieves and scores catalog tracks, and returns each result with its song ID and matching evidence. It runs locally with Python's standard library; no API key, network access, or external language model is required.

## Original project

This project extends **VibeFinder: Music Recommender Simulation** from Module 3. The original project loaded a CSV catalog and ranked tracks using a listener profile with genre, mood, and energy preferences. It returned scores and reasons through a command-line interface; this version adds natural-language preference parsing, safe handling for unsupported requests, evidence-linked results, and a reliability test suite.

## Architecture overview

A request goes through a small parser that extracts supported preferences and rejects empty or unrecognized input. The system then compares those preferences with the song catalog, ranks tracks with a transparent weighted score, and returns IDs and reasons so a person can review the evidence. Automated checks cover the parser, scoring behavior, catalog validation, and safe failures. The editable Mermaid source is in [`diagrams/architecture.mmd`](diagrams/architecture.mmd).

The recommender uses rules rather than a generative model. This is a deliberately small applied recommendation system: retrieval determines which catalog records best match the request, while the scoring function explains the ranking.

## Setup

Requirements: Python 3.10 or newer. There are no third-party packages to install.

From the repository root:

```bash
python -m src.main "chill lofi for studying" --limit 3
```

Run the reliability checks:

```bash
python -m unittest discover -s tests -v
```

## Supported request language

The parser recognizes catalog genres (such as `pop`, `lofi`, `indie rock`, `jazz`, `ambient`, and `acoustic`), moods (such as `happy`, `chill`, `focused`, and `intense`), and energy cues (such as `upbeat`, `workout`, `slow`, and `quiet`). Synonyms are listed in `src/recommender.py`. The parser does not infer preferences outside that vocabulary; it returns a helpful error instead.

## Sample interactions

### Chill study music

Command:

```bash
python -m src.main "chill lofi for studying" --limit 3
```

Output:

```text
Request: chill lofi for studying
Recommendations (score + catalog evidence):
1. Library Rain — Paper Lanterns [song_id=4] | score=3.95
   genre match: lofi (+2.00); mood match: chill (+1.00); energy similarity: target 0.30, track 0.35 (+0.95)
2. Midnight Coding — LoRoom [song_id=2] | score=3.88
   genre match: lofi (+2.00); mood match: chill (+1.00); energy similarity: target 0.30, track 0.42 (+0.88)
3. Focus Flow — LoRoom [song_id=9] | score=2.90
   genre match: lofi (+2.00); energy similarity: target 0.30, track 0.40 (+0.90)
```

### Upbeat pop for a workout

Command:

```bash
python -m src.main "upbeat pop for a workout" --limit 3
```

Output:

```text
Request: upbeat pop for a workout
Recommendations (score + catalog evidence):
1. Sunrise City — Neon Echo [song_id=1] | score=2.97
   genre match: pop (+2.00); energy similarity: target 0.85, track 0.82 (+0.97)
2. Gym Hero — Max Pulse [song_id=5] | score=2.92
   genre match: pop (+2.00); energy similarity: target 0.85, track 0.93 (+0.92)
3. Golden Hour Run — Daylight Club [song_id=15] | score=1.99
   mood match: upbeat (+1.00); energy similarity: target 0.85, track 0.84 (+0.99)
```

### Energetic rock

Command:

```bash
python -m src.main "energetic rock" --limit 3
```

Output:

```text
Request: energetic rock
Recommendations (score + catalog evidence):
1. Storm Runner — Voltline [song_id=3] | score=2.94
   genre match: rock (+2.00); energy similarity: target 0.85, track 0.91 (+0.94)
2. Golden Hour Run — Daylight Club [song_id=15] | score=0.99
   energy similarity: target 0.85, track 0.84 (+0.99)
3. Sunrise City — Neon Echo [song_id=1] | score=0.97
   energy similarity: target 0.85, track 0.82 (+0.97)
```

## Design decisions and trade-offs

- **Explicit vocabulary:** a small phrase map makes behavior predictable and testable, but it does not understand arbitrary language, negation, or subtle context.
- **Transparent weights:** genre contributes 2 points, mood 1 point, and energy similarity up to 1 point. This makes the ranking easy to inspect but encodes subjective priorities.
- **Local catalog:** the 18 illustrative tracks make the project reproducible and keep requests private, but they do not represent real music availability or listener preferences.
- **No external model:** avoiding a network model removes API cost, credentials, and variability. The trade-off is that the system cannot generate nuanced conversational explanations.

## Testing summary

The standard-library test suite contains 8 checks covering catalog loading, feature bounds, phrase normalization, ranking reasons, energy similarity, positive result limits, and empty or unsupported requests. The latest run passed **8/8**. Human review remains necessary because correct arithmetic does not prove that a recommendation fits a person's taste. See [`docs/evaluation.md`](docs/evaluation.md) for the parseable evaluation table and limitations.

## Reflection

This project demonstrates how a recommendation system can connect user language to structured catalog evidence. I learned that showing the score components makes unexpected results easier to discuss, and that input validation is part of reliability rather than an afterthought. If I extended the project, I would collect feedback with consent and test a larger, more balanced catalog before changing the ranking rules.

## Portfolio summary

**VibeFinder Applied** is a dependency-free Python recommendation system that converts supported natural-language music requests into ranked catalog results with evidence, guardrails, and automated reliability checks.
