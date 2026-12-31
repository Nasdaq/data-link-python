import unittest

from nasdaqdatalink.get import _build_merged_dataset_args, _parse_dataset_code


class TestDatasetCode(unittest.TestCase):
    def test_reject_malformed_column_suffix(self):
        for code in ('ABC/DEF.1.2', 'ABC/DEF.0.', 'ABC/DEF.3.text', 'ABC/DEF.'):
            with self.assertRaises(ValueError):
                _parse_dataset_code(code)
            with self.assertRaises(ValueError):
                _build_merged_dataset_args(['ABC/XYZ', code])

    def test_preserve_valid_column_and_plain_code(self):
        self.assertEqual(_build_merged_dataset_args(['ABC/DEF.12', 'ABC/XYZ']),
                         [('ABC/DEF', {'column_index': [12]}), 'ABC/XYZ'])
