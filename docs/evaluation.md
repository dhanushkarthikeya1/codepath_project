# Reliability and Human Evaluation

## Automated checks

Command: `python -m unittest discover -s tests -v`

Latest observed result: **8 tests passed, 0 failed**.

| Check | Expected behavior | Result |
| --- | --- | --- |
| Catalog validation | Loads 18 records with energy in the 0–1 range | Pass |
| Preference extraction | Parses genre, mood, and high-energy cues | Pass |
| Synonym normalization | Maps “calm lo-fi for studying” to lofi/chill/low energy | Pass |
| Empty request | Returns an actionable `QueryError` | Pass |
| Unsupported request | Does not invent a preference; asks for supported terms | Pass |
| Feature ranking | Exact genre and mood matches rank with explanations | Pass |
| Energy ranking | Closest track to target energy ranks first | Pass |
| Invalid result limit | Rejects a zero limit with a clear error | Pass |

## Human review checklist

These are qualitative checks against the known catalog, not a user study.

| Test input | Review criterion | Observed result |
| --- | --- | --- |
| `chill lofi for studying` | Lofi/chill records should lead; reasons should show feature matches | Pass: Library Rain and Midnight Coding rank first |
| `upbeat pop for a workout` | Pop tracks near the high-energy target should lead | Pass: Sunrise City and Gym Hero rank first |
| `energetic rock` | Rock tracks near the high-energy target should lead | Pass: Storm Runner ranks first |
| `recommend something nice` | Unsupported vague input should fail safely | Pass: parser asks for a supported genre, mood, or energy cue |

## Interpretation

The checks confirm expected behavior for these examples only. They do not show that the ranker reflects a broad population's taste, and the synthetic catalog limits conclusions about fairness or relevance. The CLI logs catalog-load and validation errors; results should be reviewed by a person.
