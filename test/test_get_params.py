import unittest
import warnings

from nasdaqdatalink.get import OLD_TO_NEW_PARAMS, _convert_params_to_v3


class TestAliases(unittest.TestCase):
    def test_modern_arguments_win_without_leaking_deprecated_keys(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', DeprecationWarning)
            for old, new in OLD_TO_NEW_PARAMS.items():
                params = {old: 'legacy', new: 'current', 'rows': 5}
                _convert_params_to_v3(params)
                self.assertEqual(params, {new: 'current', 'rows': 5})
                params = {old: 'legacy'}
                _convert_params_to_v3(params)
                self.assertEqual(params, {new: 'legacy'})
