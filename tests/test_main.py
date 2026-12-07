import csv,io,unittest
from main import run
class Tests(unittest.TestCase):
 def test_sample(self):
  rows=list(csv.DictReader(io.StringIO("plant,last_watered,interval_days\nBasil,2026-01-01,7\n")))
  result=run(rows)
  assert len(result['plants'])==1
if __name__=="__main__": unittest.main()
