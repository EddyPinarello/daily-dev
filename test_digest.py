import unittest
from unittest.mock import patch
import digest


def story(i, title="Python"):
    return {"id":i, "type":"story", "url":f"https://example.org/{i}", "title":title+str(i)}


class Tests(unittest.TestCase):
    def test_duplicates_and_unsafe_links(self):
        old = digest.select([story(1)], [])
        self.assertEqual(digest.select([story(1),dict(story(2), url="https://example.org/1"),
                                        dict(story(3),url="javascript:bad")],old), [])

    def test_volume_and_balance(self):
        rows = [story(i, "AI ") for i in range(25)] + [story(30,"Python ")]
        chosen = digest.select(rows, [])
        self.assertEqual(len(chosen),18)
        self.assertIn(30,[s["id"] for s in chosen])

    def test_no_paid_fallback(self):
        with patch("digest.http.urlopen", side_effect=OSError):
            picked = [story(1)]
            digest.summarize(picked,[{"id":1,"post":"Test","comments":[]}])
            self.assertNotIn("brief",picked[0])
        self.assertTrue(all(m.endswith("-free") for m in digest.MODELS))
