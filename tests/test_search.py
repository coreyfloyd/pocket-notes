import unittest
from pocket_notes.__main__ import search


class SearchTest(unittest.TestCase):
    def test_matches_text_and_tags(self):
        notes = [{'text': 'Buy coffee beans', 'tags': ['errands']}, {'text': 'Call the bank', 'tags': []}]
        self.assertEqual(search(notes, 'COFFEE'), notes[:1])
        self.assertEqual(search(notes, 'errands'), notes[:1])


if __name__ == '__main__':
    unittest.main()
