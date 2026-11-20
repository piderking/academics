import pypdf
import sys

sys.stdout.reconfigure(encoding='utf-8')
reader = pypdf.PdfReader(r"C:\Users\pider\Downloads\asian chic.pdf")
print("Num pages:", len(reader.pages))
for i in range(min(5, len(reader.pages))):
    print(f"--- PAGE {i+1} ---")
    print(reader.pages[i].extract_text()[:400])
