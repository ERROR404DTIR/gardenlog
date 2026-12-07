#!/usr/bin/env python3
"""List plants due for watering using last-watered dates and intervals."""
import argparse,csv,json,sys
from pathlib import Path
REQUIRED=["plant","last_watered","interval_days"]
def run(rows):
    from datetime import date
        today=date.today(); out=[]
        for r in rows:
            interval=int(r['interval_days']); due=date.fromisoformat(r['last_watered']).toordinal()+interval
            if interval<1: raise ValueError('interval_days must be positive')
            due_date=date.fromordinal(due); out.append({'plant':r['plant'],'due':due_date.isoformat(),'days_overdue':max(0,(today-due_date).days)})
        return {'plants':out,'overdue_count':sum(x['days_overdue']>0 for x in out)}
def main():
 p=argparse.ArgumentParser(description="List plants due for watering using last-watered dates and intervals."); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 try:
  with a.input.open(newline="",encoding="utf-8-sig") as f:
   reader=csv.DictReader(f); missing=set(REQUIRED)-set(reader.fieldnames or [])
   if missing: raise ValueError("missing columns: "+", ".join(sorted(missing)))
   result=run(list(reader))
  data=json.dumps(result,indent=2,ensure_ascii=False)
  if a.output: a.output.write_text(data+"\n",encoding="utf-8")
  else: print(data)
 except (OSError,ValueError,KeyError,TypeError) as e: print("error: "+str(e),file=sys.stderr); return 2
 return 0
if __name__=="__main__": raise SystemExit(main())
