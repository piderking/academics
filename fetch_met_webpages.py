import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

for obj_id in [16987, 156373]:
    url = f"https://www.metmuseum.org/art/collection/search/{obj_id}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            print(f"=== HTML SNIPPET FOR {obj_id} ===")
            # Look for description or overview
            desc_matches = re.findall(r'<div class="artwork__intro__description"[^>]*>(.*?)</div>', html, re.DOTALL)
            if desc_matches:
                print("Intro desc:", desc_matches[0][:500])
            
            # Find any text inside article or description tags
            text_blocks = re.findall(r'<p[^>]*>(.*?)</p>', html)
            for p in text_blocks[:8]:
                clean_p = re.sub(r'<[^>]+>', '', p).strip()
                if len(clean_p) > 50:
                    print("  P:", clean_p[:200])
            print()
    except Exception as e:
        print(f"Error: {e}")
