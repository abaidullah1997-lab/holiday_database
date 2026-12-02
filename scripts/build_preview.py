"""Generate separate, explicitly unofficial fixed-date previews; never overwrite approved data."""
import json
from pathlib import Path
from datetime import date
fixed={'ES':[(1,1,0,'new'),(1,6,0,'kings'),(5,1,0,'labour'),(6,24,1,'john'),(9,11,1,'diada'),(9,24,2,'merce'),(10,12,0,'spain'),(12,8,0,'immaculate'),(12,25,0,'christmas')], 'PK':[(2,5,0,'kashmir'),(3,23,0,'pakday'),(5,1,0,'labour'),(8,14,0,'pkind'),(11,9,0,'iqbal'),(12,25,0,'quaid')], 'IN':[(1,26,0,'republic'),(8,15,0,'inind'),(10,2,0,'gandhi')]}
result={'schema_version':1,'warning':'Fixed-date candidates only; not official work holidays. Observance, substitutions and movable holidays require official confirmation.','calendars':{}}
for country, rows in fixed.items():
 result['calendars'][country]={}
 for year in range(2025,2051):
  holidays=[]
  for month,day,kind,id in rows:
   date(year,month,day)
   holidays.append(dict(month=month,day=day,type=kind,id=id))
  result['calendars'][country][str(year)]={'status':'unverified_fixed_date_preview','holidays':holidays}
Path('holiday_previews.json').write_text(json.dumps(result,indent=2)+'\n')
