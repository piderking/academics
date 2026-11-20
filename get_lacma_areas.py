import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
url = 'https://collections.lacma.org/search'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
    
    # search for collecting area facets or text
    print("Length of HTML:", len(html))
    idx = html.find("Collecting Area")
    if idx != -1:
        print("Snippet around Collecting Area:")
        print(html[idx:idx+2500])
    else:
        print("Collecting Area not found directly.")
except Exception as e:
    print("Error:", e)
