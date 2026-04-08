import musicbrainzngs
import requests
import os
import re
import syncedlyrics

# Initialize MusicBrainz
musicbrainzngs.set_useragent("Mp3Renamer", "2.0", "contact@mp3renamer.com")

def clean_query(query):
    """Clean filename for better search results"""
    # Remove extension
    query = os.path.splitext(query)[0]
    # Remove extra spaces, underscores, and common junk
    query = re.sub(r'[_.-]', ' ', query)
    query = re.sub(r'\s+', ' ', query).strip()
    return query

def fetch_metadata(query):
    """
    Search MusicBrainz for the best recording match.
    Returns a dict with title, artist, album, genre, and release_id.
    """
    try:
        cleaned = clean_query(query)
        # Search for recordings
        result = musicbrainzngs.search_recordings(query=cleaned, limit=5)
        
        if not result.get('recording-list'):
            return None
            
        # Get the first match
        best_match = result['recording-list'][0]
        
        # Extract details
        title = best_match.get('title')
        artist = best_match.get('artist-credit', [{}])[0].get('artist', {}).get('name', 'Unknown Artist')
        
        # Get album info from releases
        album = "Unknown Album"
        release_id = None
        if best_match.get('release-list'):
            release = best_match['release-list'][0]
            album = release.get('title', 'Unknown Album')
            release_id = release.get('id')
            
        # Get genre from tags or artist tags
        genre = "Unknown Genre"
        tags = best_match.get('tag-list', [])
        if tags:
            genre = tags[0].get('name', 'Unknown Genre').capitalize()

        return {
            'title': title,
            'artist': artist,
            'album': album,
            'genre': genre,
            'release_id': release_id
        }
    except Exception as e:
        print(f"Metadata search error: {e}")
        return None

def fetch_cover_art(release_id):
    """
    Fetch the front cover art URL for a given release ID using Cover Art Archive.
    """
    if not release_id:
        return None
        
    try:
        url = f"https://coverartarchive.org/release/{release_id}/front"
        response = requests.get(url, timeout=10, allow_redirects=True)
        if response.status_code == 200:
            return response.content
    except Exception as e:
        print(f"Cover art fetch error: {e}")
    return None

def fetch_lyrics(query):
    """
    Search and fetch lyrics for a song (synced if available).
    """
    try:
        cleaned = clean_query(query)
        # Search for lyrics
        lrc = syncedlyrics.search(cleaned)
        return lrc
    except Exception as e:
        print(f"Lyrics search error: {e}")
    return None
