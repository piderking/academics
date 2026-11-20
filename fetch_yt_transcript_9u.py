from youtube_transcript_api import YouTubeTranscriptApi
import sys

sys.stdout.reconfigure(encoding='utf-8')
video_id = '9u73njhFvwo'
try:
    transcript = YouTubeTranscriptApi().fetch(video_id, languages=['en', 'en-US'])
    text = " ".join([s.text for s in transcript.snippets])
    print(f"Retrieved transcript! Length: {len(text)} chars")
    print(text[:1000])
except Exception as e:
    print(f"Error: {e}")
