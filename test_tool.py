import unittest
from tool import check
class TestDemo(unittest.TestCase):
 def test_launch(self):self.assertEqual(check([{"event":"launch","time_ms":0}])["status"],"ok")
 def test_invalid(self):self.assertEqual(check([{"event":"background","time_ms":0}])["status"],"issues")
 def test_time(self):self.assertEqual(check([{"event":"launch","time_ms":2},{"event":"close","time_ms":1}])["status"],"issues")
 def test_close(self):self.assertEqual(check([{"event":"launch","time_ms":0},{"event":"close","time_ms":1}])["final_state"],"closed")
