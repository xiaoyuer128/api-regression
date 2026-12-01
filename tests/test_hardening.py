import unittest
from test_api_regression import api

class Hardening(unittest.TestCase):
    def test_strict_json(self):
        for raw in ('{"x":1,"x":2}','NaN','Infinity','1e9999'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):api.strict_json(raw)
        self.assertEqual(api.strict_json('{"x":2}'), {'x':2})
    def test_no_embedded_query(self):
        case={'method':'GET','path':'/health?secret=1','expected_statuses':[200]}
        with self.assertRaises(ValueError):api.execute({'cases':[case],'skipped':[]},'http://127.0.0.1',True)
