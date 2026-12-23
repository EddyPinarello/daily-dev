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
        with patch("digest.local_api", return_value=None), patch("digest.http.urlopen", side_effect=OSError):
            picked = [story(1)]
            digest.summarize(picked,[{"id":1,"post":"Test","comments":[]}])
            self.assertNotIn("brief",picked[0])
        self.assertTrue(all(m.endswith("-free") for m in digest.MODELS))

    def test_backup_model_after_provider_error(self):
        import io
        import json
        brief = ("A developer compared two ways to process incoming events in a small web service. "
                 "The first version writes each event immediately while the second collects them into batches. "
                 "Batching cut the number of database calls but made individual events wait longer. "
                 "The author recommends measuring both throughput and latency before choosing a batch size.")
        reply = io.BytesIO(json.dumps({"choices":[{"message":{"content":brief}}]}).encode())
        rows = [story(1)]
        with patch.object(digest, "MODELS", ["first-free", "qwen-local-free"]), \
             patch("digest.local_api", return_value="http://127.0.0.1:18871/v1/chat/completions"), \
             patch("digest.http.urlopen", side_effect=[OSError, reply]):
            digest.summarize(rows, [{"id":1, "title":"Test", "post":"test", "comments":[]}])
        self.assertEqual(rows[0]["model"], "qwen-local-free")
        self.assertEqual(rows[0]["brief"], brief)

    def test_weekly_ranking_cutoff_and_deduplication(self):
        import json
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as tmp:
            files = []
            for day, points in [(12, 10), (6, 90), (5, 1000)]:
                file = Path(tmp) / f"2026-03-{day:02}-06.json"
                rows = [dict(story(i), points=points+i, comments=2) for i in range(12)]
                file.write_text(json.dumps({"stories":rows}))
                files.append(file)
            result = digest.recap(files)["stories"]
            self.assertEqual([r["points"] for r in result], list(range(101,91,-1)))

    def test_local_copy_falls_back_to_excerpt(self):
        import io
        import json
        copied = "This is an example of a long passage copied from a comment."
        reply = io.BytesIO(json.dumps({"choices":[{"message":{"content":copied}}]}).encode())
        rows = [story(1)]
        with patch.object(digest, "MODELS", ["qwen-local-free"]), \
             patch("digest.local_api", return_value="http://127.0.0.1:18871/v1/chat/completions"), \
             patch("digest.http.urlopen", side_effect=[reply,OSError]):
            digest.summarize(rows, [{"id":1, "title":"Test", "post":"", "comments":[copied]}])
        self.assertNotIn("brief", rows[0])

    def test_summary_needs_detail(self):
        evidence = {"post": "", "comments": []}
        self.assertFalse(digest.valid_summary("Readers discuss a new project.", evidence))
        self.assertFalse(digest.valid_summary("A long sentence " * 22 + ".", evidence))

    def test_article_preferred_and_transient(self):
        row = dict(story(1), _text="post", _kids=[])
        with patch("article.extract", return_value="Article text"):
            source = digest.discussion(row)
        self.assertEqual(source["article"], "Article text")
        self.assertNotIn("article", row)
        self.assertFalse(source["post"])

    def test_private_address_skipped(self):
        with patch("article.subprocess.run") as run:
            self.assertEqual(digest.article.extract("https://127.0.0.1/test"), "")
            run.assert_not_called()

    def test_comments_balance_rank_and_variety(self):
        comments = [
            ("ann", "I love this project because it works on an older laptop without drivers."),
            ("ann", "However it took several attempts to get the display to work correctly."),
            ("bob", "Great product with a clear, detailed manual and several new features."),
            ("cal", "The problem here is the amount of storage needed for small deployments."),
            ("deb", "My team deployed this last week and was able to drop a dependency.")]
        with patch("digest.item", side_effect=lambda i:dict(zip(("by","text"),comments[i]))):
            self.assertEqual([x["by"] for x in digest.highlights(range(5))], ["ann","cal","deb"])
