import os,tempfile,unittest
from app import ledger
class CoreTests(unittest.TestCase):
 def setUp(self):
  self.f=tempfile.NamedTemporaryFile(delete=False); self.f.close(); ledger.DATABASE_PATH=self.f.name
 def tearDown(self): os.unlink(self.f.name)
 def test_chain(self):
  ledger.add_event({"event_type":"RECORD_CREATED","actor_id":"synthetic-a","resource_id":"resource-a","action":"create","outcome":"success"})
  self.assertTrue(ledger.verify()["valid"])
 def test_tamper(self):
  ledger.add_event({"event_type":"RECORD_CREATED","actor_id":"synthetic-a","resource_id":"resource-a","action":"create","outcome":"success"})
  with ledger.connect() as c: c.execute("UPDATE events SET outcome='failure' WHERE sequence=1")
  self.assertFalse(ledger.verify()["valid"])
if __name__=="__main__": unittest.main()
