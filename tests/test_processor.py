import unittest
from data_fetcher import fetch_data
from data_processor import group_issues, format_alert

class ProcessorTest(unittest.TestCase):
    def test_mock_data(self):
        groups = group_issues(fetch_data())
        self.assertEqual(sum(map(len, groups.values())), 2)
        self.assertNotIn("DEMO-003", format_alert(groups))

    def test_empty(self):
        self.assertEqual(group_issues({"items": []}), {})
        self.assertIn("0 open issues", format_alert({}))

if __name__ == "__main__":
    unittest.main()
