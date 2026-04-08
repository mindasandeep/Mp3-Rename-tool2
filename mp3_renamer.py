#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MP3 Renamer - Renames audio files based on metadata title
फाइलों को उनके मेटाडाटा के title से रीनेम करता है 
"""
# test comment
import os
import sys
from pathlib import Path
from mutagen.easyid3 import EasyID3
from mutagen.flac import FLAC
from mutagen.oggvorbis import OggVorbis
from mutagen.wave import WAVE

# Supported audio formats
AUDIO_EXTENSIONS = {'.mp3', '.flac', '.ogg', '.wav', '.m4a'}

def get_metadata_title(file_path):
    """
    Extract title from audio file metadata
    मेटाडाटा से title निकालता है
    """
    ext = file_path.suffix.lower()
    
    try:
        if ext == '.mp3':
            audio = EasyID3(file_path)
            title = audio.get('title', [None])[0]
        elif ext == '.flac':
            audio = FLAC(file_path)
            title = audio.get('title', [None])[0]
        elif ext == '.ogg':
            audio = OggVorbis(file_path)
            title = audio.get('title', [None])[0]
        elif ext == '.wav':
            try:
                audio = WAVE(file_path)
                title = audio.get('title', [None])[0] if audio else None
            except:
                title = None
        else:
            title = None
        
        return title
    except Exception as e:
        print(f"❌ Error reading {file_path.name}: {e}")
        return None

def sanitize_filename(filename):
    """
    Remove invalid characters from filename
    फाइल नाम से invalid characters हटाता है
    """
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '')
    return filename.strip()

def rename_audio_files(directory=None, dry_run=False):
    """
    Rename all audio files based on their metadata title
    سभी ऑडियो फाइलों को उनके title के आधार पर रीनेम करता है
    
    Args:
        directory: Path to directory (default: current directory)
        dry_run: If True, only show what would be renamed
    """
    if directory is None:
        directory = os.getcwd()
    
    directory = Path(directory)
    
    print(f"\n📁 फोल्डर: {directory}")
    print(f"🔍 ऑडियो फाइलें ढूंढ रहे हैं...\n")
    
    audio_files = [f for f in directory.iterdir() 
                   if f.is_file() and f.suffix.lower() in AUDIO_EXTENSIONS]
    
    if not audio_files:
        print("⚠️  कोई ऑडियो फाइल नहीं मिली!")
        return
    
    print(f"📊 कुल फाइलें: {len(audio_files)}\n")
    
    renamed_count = 0
    
    for file_path in audio_files:
        print(f"📄 फाइल: {file_path.name}")
        
        title = get_metadata_title(file_path)
        
        if not title:
            print("   ⚠️  मेटाडाटा में title नहीं मिला\n")
            continue
        
        # Sanitize the title
        new_name = sanitize_filename(title) + file_path.suffix
        new_path = file_path.parent / new_name
        
        if new_path == file_path:
            print("   ℹ️  नाम पहले से ही सही है\n")
            continue
        
        # Check if file already exists
        if new_path.exists():
            print(f"   ❌ फाइल पहले से मौजूद है: {new_name}")
            print(f"      {new_path}\n")
            continue
        
        print(f"   ✓ Title: {title}")
        print(f"   → नया नाम: {new_name}")
        
        if dry_run:
            print("   [DRY RUN - नहीं बदला गया]\n")
        else:
            try:
                file_path.rename(new_path)
                print("   ✅ रीनेम सफल!\n")
                renamed_count += 1
            except Exception as e:
                print(f"   ❌ रीनेम विफल: {e}\n")
    
    print(f"\n{'='*50}")
    print(f"✨ कुल रीनेम किए गए: {renamed_count}/{len(audio_files)}")
    print(f"{'='*50}\n")

if __name__ == "__main__":
    # Check if dry run mode
    dry_run = '--dry-run' in sys.argv or '-d' in sys.argv
    
    # Get directory from command line argument or use current directory
    if len(sys.argv) > 1 and not sys.argv[1].startswith('-'):
        target_dir = sys.argv[1]
    else:
        target_dir = None
    
    if dry_run:
        print("🔄 DRY RUN MODE - कोई फाइल नहीं बदली जाएगी\n")
    
    rename_audio_files(directory=target_dir, dry_run=dry_run)
