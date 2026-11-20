with open("G:/My Drive/Academics/lecture_transcript_9u.txt", "w", encoding="utf-8") as f:
    f.write(text)

# Let's inspect paragraphs/sections of the lecture transcript
lines = [text[i:i+800] for i in range(0, len(text), 800)]
for idx, chunk in enumerate(lines):
    print(f"=== CHUNK {idx+1} ===")
    print(chunk)
    print()
