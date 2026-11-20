import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
url = "https://collectionapi.metmuseum.org/public/collection/v1/departments"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print("Met Departments:")
        for d in data.get("departments", []):
            print(f"  {d['departmentId']}: {d['displayName']}")
except Exception as e:
    print("Error:", e)
