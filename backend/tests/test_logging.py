import unittest
from app.auditlog import safe_fields
class LoggingTests(unittest.TestCase):
 def test_allowlist(self):
  x=safe_fields({"outcome":"success","payload":"whole event"})
  self.assertEqual(x,{"outcome":"success"})
 def test_secret_rejected(self):
  self.assertNotIn("outcome",safe_fields({"outcome":"secret-token"}))
if __name__=="__main__": unittest.main()
