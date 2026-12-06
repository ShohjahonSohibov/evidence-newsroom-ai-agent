import unittest
from newsroom import Article, deduplicate, evidence_record


class NewsroomTests(unittest.TestCase):
    def test_merges_tracking_url_duplicates_and_keeps_sources(self):
        items = [Article("https://example.test/a?utm_source=x", "New model", "feed-a"), Article("https://example.test/a", "New model", "feed-b")]
        merged = deduplicate(items)
        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0].sources, ["feed-a", "feed-b"])

    def test_evidence_record_retains_provenance(self):
        record = evidence_record(Article("https://example.test/a", "A", "feed"), "summary", 0.8)
        self.assertEqual(record["sources"], ["feed"])


if __name__ == "__main__":
    unittest.main()
