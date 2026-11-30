"""Reliability checks for query parsing, ranking, and safe failures."""
import unittest
from pathlib import Path

from src.recommender import Preferences, QueryError, load_songs, parse_query, rank_songs, recommend

ROOT = Path(__file__).resolve().parents[1]


class RecommenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.songs = load_songs(ROOT / "data" / "songs.csv")

    def test_catalog_has_18_valid_songs(self):
        self.assertEqual(len(self.songs), 18)
        self.assertTrue(all(0.0 <= song["energy"] <= 1.0 for song in self.songs))

    def test_query_extracts_genre_mood_and_energy(self):
        self.assertEqual(parse_query("upbeat pop for a workout"), Preferences("pop", "upbeat", 0.85))

    def test_query_synonyms_are_normalized(self):
        self.assertEqual(parse_query("calm lo-fi for studying"), Preferences("lofi", "chill", 0.30))

    def test_empty_query_fails_with_actionable_error(self):
        with self.assertRaisesRegex(QueryError, "Enter a request"):
            parse_query("   ")

    def test_unrecognized_query_does_not_make_up_preferences(self):
        with self.assertRaisesRegex(QueryError, "couldn't find a supported preference"):
            recommend("recommend something nice", self.songs)

    def test_genre_and_mood_matches_rank_first_and_show_reasons(self):
        prefs, results = recommend("chill lofi", self.songs, limit=3)
        self.assertEqual((prefs.genre, prefs.mood), ("lofi", "chill"))
        self.assertEqual(results[0].song["title"], "Library Rain")
        self.assertIn("genre match: lofi", "; ".join(results[0].reasons))
        self.assertIn("mood match: chill", "; ".join(results[0].reasons))

    def test_energy_similarity_rewards_closeness_to_target(self):
        prefs = Preferences(target_energy=0.90)
        results = rank_songs(prefs, self.songs, limit=2)
        self.assertEqual(results[0].song["title"], "Storm Runner")
        self.assertIn("energy similarity", results[0].reasons[0])

    def test_limit_must_be_positive(self):
        with self.assertRaisesRegex(ValueError, "at least 1"):
            rank_songs(Preferences(genre="pop"), self.songs, limit=0)


if __name__ == "__main__":
    unittest.main()
