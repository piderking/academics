import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

for obj_id in [156373, 16987]:
    url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            print(f"==========================================")
            print(f"MET OBJECT {obj_id}")
            print(f"==========================================")
            for k, v in data.items():
                if v and k not in ['constituents']:
                    print(f"  {k}: {v}")
    except Exception as e:
        print(f"Error fetching Met object {obj_id}: {e}")
