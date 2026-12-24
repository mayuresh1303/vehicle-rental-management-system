import tempfile,unittest
from pathlib import Path
import database,app
class AppTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); database.DB_PATH=Path(self.tmp.name)/'test.db'; database.init_db(); app.app.config['TESTING']=True; self.client=app.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def test_dashboard(self): self.assertEqual(self.client.get('/').status_code,200)
 def test_vehicles(self): self.assertEqual(self.client.get('/vehicles').status_code,200)
 def test_customers(self): self.assertEqual(self.client.get('/customers').status_code,200)
 def test_reports(self): self.assertEqual(self.client.get('/reports').status_code,200)
 def test_rental_flow(self):
  d=database.get_db(); v=d.execute('select id from vehicles limit 1').fetchone()[0]; c=d.execute('select id from customers limit 1').fetchone()[0]; d.close(); self.client.post('/rentals',data={'vehicle_id':v,'customer_id':c,'start_date':'2026-12-24','end_date':'2026-12-25'}); d=database.get_db(); self.assertEqual(d.execute('select status from vehicles where id=?',(v,)).fetchone()[0],'Rented'); d.close()
if __name__=='__main__': unittest.main()
