"""Local, explainable retrieval and ranking for a small music catalog."""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


class QueryError(ValueError):
    """Raised when a request is empty or contains no supported preference."""


@dataclass(frozen=True)
class Preferences:
    genre: str | None = None
    mood: str | None = None
    target_energy: float | None = None


@dataclass(frozen=True)
class Recommendation:
    song: dict[str, Any]
    score: float
    reasons: tuple[str, ...]


GENRES = {
    "indie pop": ("indie pop", "indie-pop"),
    "indie rock": ("indie rock", "indie-rock"),
    "synthwave": ("synthwave", "synth wave"),
    "electronic": ("electronic", "edm", "electro"),
    "acoustic": ("acoustic", "unplugged"),
    "ambient": ("ambient", "atmospheric"),
    "lofi": ("lofi", "lo-fi", "lo fi"),
    "metal": ("metal", "heavy metal"),
    "dance": ("dance", "dancing"),
    "rock": ("rock",), "pop": ("pop",), "jazz": ("jazz",),
    "soul": ("soul",), "folk": ("folk",),
}
MOODS = {
    "happy": ("happy", "joyful", "cheerful"),
    "chill": ("chill", "calm", "relaxed", "peaceful", "mellow"),
    "intense": ("intense", "aggressive", "heavy"),
    "focused": ("focused", "focus", "studying", "study", "working"),
    "moody": ("moody", "dark", "melancholy"),
    "euphoric": ("euphoric", "uplifting"),
    "upbeat": ("upbeat",),
    "nostalgic": ("nostalgic", "nostalgia"),
    "peaceful": ("peaceful",), "relaxed": ("relaxed",),
}


def _contains_phrase(text: str, phrase: str) -> bool:
    return re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])", text) is not None


def _first_match(text: str, vocabulary: dict[str, tuple[str, ...]]) -> str | None:
    """Choose the first matching phrase in the user's request."""
    matches = []
    for order, (canonical, phrases) in enumerate(vocabulary.items()):
        for phrase in phrases:
            match = re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])", text)
            if match:
                matches.append((match.start(), order, canonical))
    return min(matches)[2] if matches else None


def parse_query(query: str) -> Preferences:
    """Map supported natural-language preference phrases to a profile."""
    if not isinstance(query, str) or not query.strip():
        raise QueryError("Enter a request with a genre, mood, or energy preference.")
    text = re.sub(r"[^a-z0-9]+", " ", query.casefold()).strip()
    genre = _first_match(text, GENRES)
    mood = _first_match(text, MOODS)
    high_energy = any(_contains_phrase(text, p) for p in ("high energy", "energetic", "upbeat", "workout", "gym", "run", "running"))
    low_energy = any(_contains_phrase(text, p) for p in ("low energy", "slow", "quiet", "calm", "chill", "relaxed", "peaceful"))
    energy = 0.85 if high_energy else (0.30 if low_energy else None)
    if genre is None and mood is None and energy is None:
        raise QueryError("I couldn't find a supported preference. Try a genre (like pop or jazz), mood (like chill or focused), or energy (like upbeat or slow).")
    return Preferences(genre=genre, mood=mood, target_energy=energy)


def load_songs(path: str | Path) -> list[dict[str, Any]]:
    """Load and validate catalog rows from CSV."""
    required = {"id", "title", "artist", "genre", "mood", "energy", "tempo_bpm", "valence", "danceability", "acousticness"}
    songs: list[dict[str, Any]] = []
    with Path(path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Catalog is missing columns: {', '.join(sorted(missing))}")
        for line, row in enumerate(reader, start=2):
            try:
                row["id"] = int(row["id"])
                for field in ("energy", "tempo_bpm", "valence", "danceability", "acousticness"):
                    row[field] = float(row[field])
                if not 0.0 <= row["energy"] <= 1.0:
                    raise ValueError("energy must be between 0 and 1")
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid catalog value on CSV row {line}: {exc}") from exc
            songs.append(row)
    if not songs:
        raise ValueError("Catalog contains no songs.")
    return songs


def rank_songs(preferences: Preferences, songs: list[dict[str, Any]], limit: int = 5) -> list[Recommendation]:
    """Score every track against retrieved preferences and return top matches."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    ranked: list[tuple[int, Recommendation]] = []
    for index, song in enumerate(songs):
        score = 0.0
        reasons: list[str] = []
        if preferences.genre and song["genre"].casefold() == preferences.genre.casefold():
            score += 2.0
            reasons.append(f"genre match: {song['genre']} (+2.00)")
        if preferences.mood and song["mood"].casefold() == preferences.mood.casefold():
            score += 1.0
            reasons.append(f"mood match: {song['mood']} (+1.00)")
        if preferences.target_energy is not None:
            similarity = 1.0 - abs(song["energy"] - preferences.target_energy)
            score += similarity
            reasons.append(f"energy similarity: target {preferences.target_energy:.2f}, track {song['energy']:.2f} (+{similarity:.2f})")
        if not reasons:
            reasons.append("No exact catalog feature matched; score is zero.")
        ranked.append((index, Recommendation(song=song, score=score, reasons=tuple(reasons))))
    ranked.sort(key=lambda pair: (-pair[1].score, pair[0]))
    return [item for _, item in ranked[:limit]]


def recommend(query: str, songs: list[dict[str, Any]], limit: int = 5) -> tuple[Preferences, list[Recommendation]]:
    """Retrieve preference signals from a text request and rank catalog evidence."""
    preferences = parse_query(query)
    return preferences, rank_songs(preferences, songs, limit)
