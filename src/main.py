"""Command-line entry point for VibeFinder Applied."""
import argparse
import logging
from pathlib import Path

from src.recommender import QueryError, load_songs, recommend

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser(description="Find explainable music recommendations from a natural-language request.")
    parser.add_argument("query", nargs="*", help='request, e.g. "chill lofi for studying"')
    parser.add_argument("--limit", type=int, default=5, help="number of recommendations (default: 5)")
    args = parser.parse_args()
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
    try:
        songs = load_songs(ROOT / "data" / "songs.csv")
        query = " ".join(args.query)
        preferences, results = recommend(query, songs, args.limit)
    except (QueryError, OSError, ValueError) as exc:
        logging.error("Request stopped safely: %s", exc)
        return 2
    logging.info("Loaded %d catalog records; parsed preferences: %s", len(songs), preferences)
    print(f"Request: {query}")
    print("Recommendations (score + catalog evidence):")
    for rank, result in enumerate(results, start=1):
        song = result.song
        print(f"{rank}. {song['title']} — {song['artist']} [song_id={song['id']}] | score={result.score:.2f}")
        print("   " + "; ".join(result.reasons))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
