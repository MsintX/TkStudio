import unittest
from tkstudio.widgets.catalog import CATEGORIES
from tkstudio.widgets.factory import FACTORIES

SPECIAL_FACTORIES = {"optionmenu"}

class CatalogTests(unittest.TestCase):
    def test_every_catalog_item_has_factory(self):
        missing = [
            kind for items in CATEGORIES.values()
            for _label, kind in items
            if kind not in FACTORIES and kind not in SPECIAL_FACTORIES
        ]
        self.assertEqual(missing, [])

    def test_catalog_has_multiple_categories(self):
        self.assertGreaterEqual(len(CATEGORIES), 4)

if __name__ == "__main__":
    unittest.main()
