from youtube_transcript_api import YouTubeTranscriptApi
import sys

sys.stdout.reconfigure(encoding='utf-8')
video_id = '9u73njhFvwo'
transcript = YouTubeTranscriptApi().fetch(video_id, languages=['en', 'en-US'])
text = " ".join([s.text for s in transcript.snippets])

with open("G:/My Drive/Academics/lecture_transcript_9u.txt", "w", encoding="utf-8") as f:
    f.write(text)

chunks = [text[i:i+1000] for i in range(0, len(text), 1000)]
for idx, chunk in enumerate(chunks):
    print(f"=== CHUNK {idx+1} ===")
    print(chunk)
    print()
