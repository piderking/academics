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
            print(f"=== MET OBJECT {obj_id} ===")
            print("Title:", data.get("title"))
            print("Artist/Maker:", data.get("artistDisplayName"))
            print("Department:", data.get("department"))
            print("Culture:", data.get("culture"))
            print("Period:", data.get("period"))
            print("Date:", data.get("objectDate"))
            print("Medium:", data.get("medium"))
            print("Credit Line:", data.get("creditLine"))
            print("Classification:", data.get("classification"))
            print("Repository:", data.get("repository"))
            print("Object URL:", data.get("objectURL"))
            print("Tags:", data.get("tags"))
            print()
    except Exception as e:
        print(f"Error fetching Met object {obj_id}: {e}")
