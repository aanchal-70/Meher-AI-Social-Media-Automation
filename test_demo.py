import unittest
from demo import decide, preview


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.item, self.drafts = preview("test-01"), []

    def act(self, action):
        return decide(self.item, action, self.drafts)

    def test_approve(self):
        self.assertEqual(self.act("approve"), "draft_created")
        self.assertIn(self.item["content"]["caption"], self.drafts[0]["text"])

    def test_duplicate(self):
        self.act("approve")
        self.assertEqual(self.act("approve"), "blocked")
        self.assertEqual(len(self.drafts), 1)

    def test_missing_status(self):
        del self.item["status"]
        self.assertEqual(self.act("approve"), "blocked")
        self.assertFalse(self.drafts)

    def test_reject(self):
        self.assertEqual(self.act("reject"), "rejected")
        self.assertFalse(self.drafts)

    def test_regenerate(self):
        self.assertEqual(self.act("regenerate"), "regeneration_requested")
        self.assertEqual(self.act("approve"), "blocked")
        self.assertFalse(self.drafts)
