import argparse
import json
import sys
import requests
import re

try:
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    print(json.dumps({"error": "Missing dependency. Please run: pip install youtube-transcript-api"}))
    sys.exit(1)

def get_video_title(video_id):
    # Lightweight scrape to get title without API key
    try:
        url = f"https://www.youtube.com/watch?v={video_id}"
        resp = requests.get(url, timeout=5)
        matches = re.findall(r'<title>(.*?)</title>', resp.text)
        if matches:
            return matches[0].replace(" - YouTube", "")
        return "Unknown Title"
    except:
        return "Unknown Title"

def format_transcript(transcript, fmt="txt"):
    if fmt == "srt":
        output = ""
        for i, entry in enumerate(transcript):
            start = entry['start']
            end = start + entry['duration']
            
            # Helper to format seconds to HH:MM:SS,mmm
            def to_srt_time(seconds):
                h = int(seconds // 3600)
                m = int((seconds % 3600) // 60)
                s = int(seconds % 60)
                ms = int((seconds * 1000) % 1000)
                return f"{h:02}:{m:02}:{s:02},{ms:03}"
                
            output += f"{i+1}\n{to_srt_time(start)} --> {to_srt_time(end)}\n{entry['text']}\n\n"
        return output
    else:
        # Plain text
        return " ".join([t['text'] for t in transcript])

def get_transcript_for_id(video_id, search_term=None, lang='en'):
    try:
        title = get_video_title(video_id)
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=[lang])
        
        matches = []
        full_text = ""
        
        if search_term:
            lower_search = search_term.lower()
            for i, segment in enumerate(transcript):
                text = segment['text']
                if lower_search in text.lower():
                    matches.append({
                        "text": text,
                        "start": segment['start'],
                        "url": f"https://youtu.be/{video_id}?t={int(segment['start'])}"
                    })
            return {"video_id": video_id, "title": title, "matches": matches}
        else:
            return {"video_id": video_id, "title": title, "transcript": transcript}

    except Exception as e:
        return {"video_id": video_id, "error": str(e)}

def process_request(target_id, is_playlist=False, search_term=None, lang='en', output_format="json"):
    results = []
    video_ids = []
    
    if is_playlist:
        # Quick & Dirty Playlist Scrape (first 20 videos)
        try:
            url = f"https://www.youtube.com/playlist?list={target_id}"
            resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
            # Look for videoId":"..." pattern
            found = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', resp.text)
            video_ids = list(dict.fromkeys(found))[:10] # Unique & Limit 10
        except Exception as e:
            print(json.dumps({"error": f"Failed to parse playlist: {str(e)}"}))
            sys.exit(1)
    else:
        video_ids = [target_id]
        
    final_output = []
    
    for vid in video_ids:
        data = get_transcript_for_id(vid, search_term, lang)
        
        # Handle Output Formatting if not JSON and not searching
        if output_format in ["txt", "srt"] and not search_term and "transcript" in data:
            formatted = format_transcript(data["transcript"], output_format)
            print(f"--- Video: {data.get('title', vid)} ---\n{formatted}\n")
        else:
            final_output.append(data)
            
    if output_format == "json":
        print(json.dumps(final_output, indent=2))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch and search YouTube transcripts.")
    parser.add_argument("id", help="YouTube Video ID or Playlist ID")
    parser.add_argument("--playlist", action="store_true", help="Treat ID as Playlist")
    parser.add_argument("--search", help="Search term")
    parser.add_argument("--lang", default="en", help="Language code")
    parser.add_argument("--format", choices=["json", "txt", "srt"], default="json")
    
    args = parser.parse_args()
    
    process_request(args.id, args.playlist, args.search, args.lang, args.format)
