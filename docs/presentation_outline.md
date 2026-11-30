# VibeFinder Applied — Presentation Outline

## Slide 1 — The problem
A user knows the mood they want, but catalog search often requires selecting structured filters. VibeFinder Applied maps a short request to explicit preferences and ranks a small music catalog.

## Slide 2 — How it works
Request → phrase parser and guardrails → catalog scoring → ranked songs with evidence → human review. The editable architecture diagram is `diagrams/architecture.mmd`.

## Slide 3 — Recommendation logic
A genre match adds 2 points, a mood match adds 1 point, and energy similarity adds up to 1 point. The CLI includes song IDs and score reasons so each result can be traced to the catalog.

## Slide 4 — Reliability and responsible design
Eight automated checks cover parsing, data validation, ranking, and safe errors. The tool uses a fixed vocabulary and synthetic data; it does not claim to understand arbitrary language or learn from real listening behavior.

## Slide 5 — Demo and next steps
Run `python -m src.main "chill lofi for studying" --limit 3`. Review the output, then try `upbeat pop for a workout`. Next steps: broader licensed data, opt-in feedback, and evaluation with human relevance judgments.
