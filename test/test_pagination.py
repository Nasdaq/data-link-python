import unittest
from unittest.mock import Mock, patch

from nasdaqdatalink import ApiConfig, get_point_in_time, get_table
from nasdaqdatalink.errors.data_link_error import LimitExceededError
from nasdaqdatalink.model.datatable import Datatable
from nasdaqdatalink.model.point_in_time import PointInTime


class PaginationTest(unittest.TestCase):
    endpoints = (
        (get_table, Datatable, {}),
        (get_point_in_time, PointInTime, {'interval': 'asofdate', 'date': '2024-01-02'}),
    )

    @patch.object(ApiConfig, 'page_limit', 1)
    def test_stops_before_requesting_an_extra_page(self):
        for fetch, model, options in self.endpoints:
            with self.subTest(model=model), patch.object(model, 'data') as data:
                data.return_value.meta = {'next_cursor_id': 'more'}
                with self.assertRaises(LimitExceededError):
                    fetch('TEST/TABLE', paginate=True, **options)
                data.assert_called_once()

    @patch.object(ApiConfig, 'page_limit', 2)
    def test_last_allowed_page_can_complete_the_query(self):
        for fetch, model, options in self.endpoints:
            with self.subTest(model=model), patch.object(model, 'data') as data:
                first = Mock(meta={'next_cursor_id': 'more'})
                last = Mock(meta={'next_cursor_id': None})
                data.side_effect = [first, last]
                result = fetch('TEST/TABLE', paginate=True, **options)
                data.assert_called_with(params={'qopts.cursor_id': 'more'})
                first.extend.assert_called_once_with(last)
                self.assertIs(result, first.to_pandas.return_value)
