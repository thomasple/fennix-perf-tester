import sys
import os
import urllib.request
import json
from fennol.utils.periodic_table import PERIODIC_TABLE
cid=sys.argv[1]

def fetch_molecule(cid):
  url=f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/CID/{cid}/record/JSON?record_type=3d"
  
  contents = urllib.request.urlopen(url).read()
  data=json.loads(contents)["PC_Compounds"][0]
  print(data.keys())
  species = data["atoms"]["element"]
  print(species)
  x=data["coords"][0]["conformers"][0]["x"]
  y=data["coords"][0]["conformers"][0]["y"]
  z=data["coords"][0]["conformers"][0]["z"]
  
  nat=len(species)
  filename=f"{nat}atoms_{cid}.xyz"
  with open(filename,"w") as f:
    f.write(f"{nat}\n\n")
    for i in range(nat):
      sym = PERIODIC_TABLE[species[i]]
      f.write(f"{sym}  {x[i]:15.5f} {y[i]:15.5f} {z[i]:15.5f}\n")
  print(f"molecule {cid} written to {filename}")

for cid in sys.argv[1:]:
  try:
    fetch_molecule(cid)
  except Exception as e:
    print(f"could not fetch molecule {cid} with exception:",e)
 
