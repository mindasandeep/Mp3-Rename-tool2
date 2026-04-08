#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MP3 Renamer GUI - Colorful Themes + Subfolder Support
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path
import os
from mutagen.easyid3 import EasyID3
from mutagen.id3 import ID3, APIC, TIT2, TPE1, TALB, TCON, USLT
from mutagen.flac import FLAC, Picture
from mutagen.oggvorbis import OggVorbis
from mutagen.mp4 import MP4, MP4Cover
from mutagen.wave import WAVE
import metadata_fetcher

AUDIO_EXTENSIONS = {'.mp3', '.flac', '.ogg', '.wav', '.m4a'}

THEMES = {
    "🟣 Purple Haze": {
        "bg": "#1a0a2e",
        "sidebar": "#2d1b4e",
        "accent": "#9b59b6",
        "accent2": "#6c3483",
        "text": "#f0e6ff",
        "subtext": "#c39bd3",
        "entry_bg": "#2d1b4e",
        "log_bg": "#110720",
        "log_fg": "#e8d5f5",
        "btn_bg": "#9b59b6",
        "btn_fg": "#ffffff",
        "btn_hover": "#8e44ad",
        "success": "#a569bd",
        "warning": "#f39c12",
        "error": "#e74c3c",
        "border": "#6c3483",
    },
    "🌊 Ocean Blue": {
        "bg": "#0a1628",
        "sidebar": "#0d2137",
        "accent": "#1a8cff",
        "accent2": "#0066cc",
        "text": "#e0f0ff",
        "subtext": "#89c4e1",
        "entry_bg": "#0d2137",
        "log_bg": "#060f1a",
        "log_fg": "#c5e3f7",
        "btn_bg": "#1a8cff",
        "btn_fg": "#ffffff",
        "btn_hover": "#0066cc",
        "success": "#00bcd4",
        "warning": "#ffc107",
        "error": "#ff5252",
        "border": "#1a6ea8",
    },
    "🌿 Forest Green": {
        "bg": "#0d1f0d",
        "sidebar": "#152b15",
        "accent": "#27ae60",
        "accent2": "#1e8449",
        "text": "#e8f5e9",
        "subtext": "#a9dfbf",
        "entry_bg": "#152b15",
        "log_bg": "#080f08",
        "log_fg": "#c8e6c9",
        "btn_bg": "#27ae60",
        "btn_fg": "#ffffff",
        "btn_hover": "#1e8449",
        "success": "#2ecc71",
        "warning": "#f39c12",
        "error": "#c0392b",
        "border": "#1e8449",
    },
    "🌅 Sunset Orange": {
        "bg": "#1a0a00",
        "sidebar": "#2d1500",
        "accent": "#e67e22",
        "accent2": "#ca6f1e",
        "text": "#fff3e0",
        "subtext": "#f0b27a",
        "entry_bg": "#2d1500",
        "log_bg": "#0f0600",
        "log_fg": "#fce5cd",
        "btn_bg": "#e67e22",
        "btn_fg": "#ffffff",
        "btn_hover": "#ca6f1e",
        "success": "#f39c12",
        "warning": "#e74c3c",
        "error": "#c0392b",
        "border": "#ca6f1e",
    },
    "🌑 Dark Void": {
        "bg": "#0d0d0d",
        "sidebar": "#1a1a1a",
        "accent": "#00ff88",
        "accent2": "#00cc6a",
        "text": "#e0e0e0",
        "subtext": "#a0a0a0",
        "entry_bg": "#1a1a1a",
        "log_bg": "#050505",
        "log_fg": "#d0d0d0",
        "btn_bg": "#00ff88",
        "btn_fg": "#000000",
        "btn_hover": "#00cc6a",
        "success": "#00ff88",
        "warning": "#ffcc00",
        "error": "#ff4444",
        "border": "#333333",
    },
}

class MP3RenamerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎵 MP3 Renamer Pro")
        
        # Calculate dynamic height (max 700 or 80% of screen height)
        screen_h = self.root.winfo_screenheight()
        window_h = min(720, int(screen_h * 0.8))
        window_w = 680
        
        self.root.geometry(f"{window_w}x{window_h}")
        self.root.resizable(True, True) # Allow resizing if needed
        # Set minimum size
        self.root.minsize(600, 500)
        
        # Load icon if available
        if os.path.exists("mp3_icon.ico"):
            try:
                self.root.iconbitmap("mp3_icon.ico")
            except:
                pass

        self.current_theme_name = "🟣 Purple Haze"
        self.theme = THEMES[self.current_theme_name]

        self._build_ui()
        self._apply_theme()

    def _build_ui(self):
        # ── Theme bar ──────────────────────────────────────────────
        self.theme_bar = tk.Frame(self.root)
        self.theme_bar.pack(fill=tk.X, padx=0, pady=0)

        tk.Label(self.theme_bar, text="🎨 Theme:", font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=(10, 4), pady=6)

        self.theme_var = tk.StringVar(value=self.current_theme_name)
        self.theme_menu = ttk.Combobox(self.theme_bar, textvariable=self.theme_var,
                                       values=list(THEMES.keys()), state="readonly", width=20)
        self.theme_menu.pack(side=tk.LEFT, padx=4, pady=6)
        self.theme_menu.bind("<<ComboboxSelected>>", self._on_theme_change)

        # ── Header ────────────────────────────────────────────────
        self.header_frame = tk.Frame(self.root, pady=14)
        self.header_frame.pack(fill=tk.X)

        self.title_label = tk.Label(self.header_frame, text="🎵 MP3 Renamer Pro",
                                    font=("Segoe UI", 20, "bold"))
        self.title_label.pack()

        self.subtitle_label = tk.Label(self.header_frame,
                                       text="मेटाडाटा से Title के आधार पर फाइलें रीनेम करें",
                                       font=("Segoe UI", 10))
        self.subtitle_label.pack(pady=(2, 0))

        # ── Folder selection ──────────────────────────────────────
        self.folder_frame = tk.LabelFrame(self.root, text="  📁 फोल्डर चुनें  ",
                                          font=("Segoe UI", 10, "bold"),
                                          padx=10, pady=8, bd=2, relief=tk.GROOVE)
        self.folder_frame.pack(fill=tk.X, padx=14, pady=(8, 4))

        self.folder_path = tk.StringVar(value=os.getcwd())
        self.folder_entry = tk.Entry(self.folder_frame, textvariable=self.folder_path,
                                     state='readonly', width=56, font=("Segoe UI", 9),
                                     relief=tk.FLAT, bd=4)
        self.folder_entry.pack(side=tk.LEFT, padx=(0, 6))

        self.browse_btn = tk.Button(self.folder_frame, text="ब्राउज़...",
                                    font=("Segoe UI", 9, "bold"),
                                    command=self.select_folder, relief=tk.FLAT,
                                    padx=12, pady=4, cursor="hand2")
        self.browse_btn.pack(side=tk.LEFT)

        # ── Options ───────────────────────────────────────────────
        self.options_frame = tk.LabelFrame(self.root, text="  ⚙️ विकल्प  ",
                                           font=("Segoe UI", 10, "bold"),
                                           padx=12, pady=8, bd=2, relief=tk.GROOVE)
        self.options_frame.pack(fill=tk.X, padx=14, pady=4)

        self.dry_run_var = tk.BooleanVar()
        self.dry_run_check = tk.Checkbutton(self.options_frame,
                                            text="🔍 Dry Run  (सिर्फ दिखाएं, बदलें नहीं)",
                                            variable=self.dry_run_var,
                                            font=("Segoe UI", 10), anchor=tk.W,
                                            relief=tk.FLAT, bd=0, cursor="hand2")
        self.dry_run_check.pack(anchor=tk.W, pady=3)

        self.include_subfolders_var = tk.BooleanVar(value=True)
        self.subfolder_check = tk.Checkbutton(self.options_frame,
                                              text="📂 Sub-folders भी शामिल करें  (Recursive)",
                                              variable=self.include_subfolders_var,
                                              font=("Segoe UI", 10), anchor=tk.W,
                                              relief=tk.FLAT, bd=0, cursor="hand2")
        self.subfolder_check.pack(anchor=tk.W, pady=3)

        self.show_details_var = tk.BooleanVar(value=True)
        self.details_check = tk.Checkbutton(self.options_frame,
                                            text="📋 विस्तृत जानकारी दिखाएं",
                                            variable=self.show_details_var,
                                            font=("Segoe UI", 10), anchor=tk.W,
                                            relief=tk.FLAT, bd=0, cursor="hand2")
        self.details_check.pack(anchor=tk.W, pady=3)
        
        self.auto_tag_var = tk.BooleanVar(value=False)
        self.auto_tag_check = tk.Checkbutton(self.options_frame,
                                            text="🎨 Internet Auto-Tag (Artist, Album, Genre + Cover Art)",
                                            variable=self.auto_tag_var,
                                            font=("Segoe UI", 10), anchor=tk.W,
                                            relief=tk.FLAT, bd=0, cursor="hand2")
        self.auto_tag_check.pack(anchor=tk.W, pady=3)
        
        self.fetch_lyrics_var = tk.BooleanVar(value=False)
        self.lyrics_check = tk.Checkbutton(self.options_frame,
                                          text="📜 गानों के बोल (Lyrics) भी जोड़ें",
                                          variable=self.fetch_lyrics_var,
                                          font=("Segoe UI", 10), anchor=tk.W,
                                          relief=tk.FLAT, bd=0, cursor="hand2")
        self.lyrics_check.pack(anchor=tk.W, pady=3)

        # ── Buttons ───────────────────────────────────────────────
        self.button_frame = tk.Frame(self.root)
        self.button_frame.pack(fill=tk.X, padx=14, pady=8)

        self.start_btn = tk.Button(self.button_frame, text="✅  शुरू करें",
                                   font=("Segoe UI", 11, "bold"),
                                   command=self.start_renaming, relief=tk.FLAT,
                                   padx=20, pady=8, cursor="hand2")
        self.start_btn.pack(side=tk.LEFT, padx=(0, 8), fill=tk.X, expand=True)

        self.clear_btn = tk.Button(self.button_frame, text="🗑️  साफ़ करें",
                                   font=("Segoe UI", 11, "bold"),
                                   command=self.clear_log, relief=tk.FLAT,
                                   padx=20, pady=8, cursor="hand2")
        self.clear_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # ── Log ───────────────────────────────────────────────────
        self.log_frame = tk.LabelFrame(self.root, text="  📋 लॉग  ",
                                       font=("Segoe UI", 10, "bold"),
                                       padx=8, pady=8, bd=2, relief=tk.GROOVE)
        self.log_frame.pack(fill=tk.BOTH, expand=True, padx=14, pady=(4, 8))

        # Reduced initial height to fit smaller screens
        self.log_text = scrolledtext.ScrolledText(self.log_frame, height=10, width=76,
                                                  font=("Consolas", 9), wrap=tk.WORD,
                                                  relief=tk.FLAT, bd=0)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        self.log_text.config(state=tk.DISABLED)

        # ── Status bar ────────────────────────────────────────────
        self.status_var = tk.StringVar(value="तैयार ✔")
        self.status_bar = tk.Label(self.root, textvariable=self.status_var,
                                   font=("Segoe UI", 9), anchor=tk.W,
                                   relief=tk.FLAT, pady=4, padx=10)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # hover effects
        self._add_hover(self.start_btn, "btn_hover", "btn_bg")
        self._add_hover(self.clear_btn, "btn_hover", "btn_bg")
        self._add_hover(self.browse_btn, "btn_hover", "btn_bg")

    # ── Theme helpers ─────────────────────────────────────────────
    def _add_hover(self, widget, hover_key, normal_key):
        widget.bind("<Enter>",  lambda e: widget.config(bg=self.theme[hover_key]))
        widget.bind("<Leave>",  lambda e: widget.config(bg=self.theme[normal_key]))

    def _on_theme_change(self, event=None):
        self.current_theme_name = self.theme_var.get()
        self.theme = THEMES[self.current_theme_name]
        self._apply_theme()

    def _apply_theme(self):
        t = self.theme
        self.root.config(bg=t["bg"])

        # theme bar
        self.theme_bar.config(bg=t["sidebar"])
        for child in self.theme_bar.winfo_children():
            if isinstance(child, tk.Label):
                child.config(bg=t["sidebar"], fg=t["subtext"])

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TCombobox",
                         fieldbackground=t["entry_bg"],
                         background=t["sidebar"],
                         foreground=t["text"],
                         selectbackground=t["accent"],
                         selectforeground=t["btn_fg"])

        # header
        self.header_frame.config(bg=t["bg"])
        self.title_label.config(bg=t["bg"], fg=t["accent"])
        self.subtitle_label.config(bg=t["bg"], fg=t["subtext"])

        # folder frame
        self.folder_frame.config(bg=t["bg"], fg=t["accent"], highlightbackground=t["border"])
        self.folder_entry.config(bg=t["entry_bg"], fg=t["text"],
                                 readonlybackground=t["entry_bg"],
                                 insertbackground=t["accent"])
        self.browse_btn.config(bg=t["btn_bg"], fg=t["btn_fg"])

        # options frame
        self.options_frame.config(bg=t["bg"], fg=t["accent"])
        for chk in (self.dry_run_check, self.subfolder_check, self.details_check, 
                    self.auto_tag_check, self.lyrics_check):
            chk.config(bg=t["bg"], fg=t["text"],
                       activebackground=t["bg"], activeforeground=t["accent"],
                       selectcolor=t["sidebar"])

        # buttons
        self.button_frame.config(bg=t["bg"])
        self.start_btn.config(bg=t["btn_bg"], fg=t["btn_fg"])
        self.clear_btn.config(bg=t["accent2"], fg=t["btn_fg"])

        # log
        self.log_frame.config(bg=t["bg"], fg=t["accent"])
        self.log_text.config(bg=t["log_bg"], fg=t["log_fg"],
                             insertbackground=t["accent"])

        # status bar
        self.status_bar.config(bg=t["accent2"], fg=t["btn_fg"])

    # ── Core logic ────────────────────────────────────────────────
    def select_folder(self):
        folder = filedialog.askdirectory(title="फोल्डर चुनें")
        if folder:
            self.folder_path.set(folder)

    def log(self, message):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.root.update()

    def clear_log(self):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)

    def get_metadata_title(self, file_path):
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
            else:
                title = None
            return title
        except Exception as e:
            if self.show_details_var.get():
                self.log(f"⚠️ Error: {file_path.name} - {e}")
            return None

    def sanitize_filename(self, filename):
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '')
        return filename.strip()

    def start_renaming(self):
        thread = threading.Thread(target=self._rename_files)
        thread.start()

    def _rename_files(self):
        self.status_var.set("⏳ चल रहा है...")
        self.clear_log()

        directory = Path(self.folder_path.get())
        dry_run = self.dry_run_var.get()
        include_subfolders = self.include_subfolders_var.get()
        auto_tag = self.auto_tag_var.get()
        fetch_lyrics = self.fetch_lyrics_var.get()

        self.log("=" * 54)
        self.log(f"📁 फोल्डर : {directory}")
        self.log(f"📂 Sub-folders : {'✅ शामिल (Recursive)' if include_subfolders else '❌ नहीं (सिर्फ मुख्य फोल्डर)'}")
        if auto_tag:
            self.log(f"🎨 Auto-Tag : ✅ चालू")
        if fetch_lyrics:
            self.log(f"📜 Lyrics   : ✅ चालू")
        self.log(f"🔍 ऑडियो फाइलें ढूंढ रहे हैं...")
        self.log("=" * 54 + "\n")

        if include_subfolders:
            audio_files = [f for f in directory.rglob('*')
                           if f.is_file() and f.suffix.lower() in AUDIO_EXTENSIONS]
        else:
            audio_files = [f for f in directory.iterdir()
                           if f.is_file() and f.suffix.lower() in AUDIO_EXTENSIONS]

        if not audio_files:
            self.log("⚠️  कोई ऑडियो फाइल नहीं मिली!")
            self.status_var.set("पूर्ण ✔ — कोई फाइल नहीं मिली")
            return

        self.log(f"📊 कुल फाइलें: {len(audio_files)}\n")

        renamed_count = 0
        skipped_count = 0
        error_count = 0

        for file_path in audio_files:
            try:
                rel_path = file_path.relative_to(directory)
            except ValueError:
                rel_path = file_path.name
            self.log(f"📄 {rel_path}")

            # 1. Start with existing title
            title = self.get_metadata_title(file_path)
            
            # 2. Internet Auto-Tag if enabled
            if auto_tag:
                query = title if title else file_path.name
                self.log(f"   🔍 Internet पर खोज रहे हैं: {query}...")
                meta = metadata_fetcher.fetch_metadata(query)
                
                if meta:
                    self.log(f"   ✨ जानकारी मिली: {meta['artist']} - {meta['title']}")
                    if not dry_run:
                        # Apply metadata (respecting 'no overwrite title' if title exists)
                        update_title = not bool(title)
                        success = self._apply_metadata(file_path, meta, update_title, fetch_lyrics)
                        if success:
                            self.log("   ✅ Metadata अपडेट हो गया")
                        else:
                            self.log("   ⚠️  Metadata पूर्णतः अपडेट नहीं हुआ")
                    
                    # Update local title variable for renaming
                    if not title or (not update_title and not title):
                         title = meta['title']
                else:
                    self.log(f"   ⚠️  Internet पर नहीं मिला")

            # 3. Rename logic
            if not title:
                # Reload title in case auto-tag updated it
                title = self.get_metadata_title(file_path)

            if not title:
                self.log("   ⚠️  Title नहीं मिला\n")
                skipped_count += 1
                continue

            new_name = self.sanitize_filename(title) + file_path.suffix
            new_path = file_path.parent / new_name

            if new_path == file_path:
                self.log("   ℹ️  नाम पहले से ही सही है\n")
                skipped_count += 1
                continue

            if new_path.exists():
                self.log(f"   ❌ फाइल पहले से मौजूद: {new_name}\n")
                error_count += 1
                continue

            if self.show_details_var.get():
                self.log(f"   → नया नाम: {new_name}")

            if dry_run:
                self.log("   [DRY RUN]\n")
            else:
                try:
                    file_path.rename(new_path)
                    self.log("   ✅ सफल!\n")
                    renamed_count += 1
                except Exception as e:
                    self.log(f"   ❌ विफल: {e}\n")
                    error_count += 1

        self.log("=" * 54)
        self.log(f"✅ रीनेम किए गए : {renamed_count}")
        self.log(f"⏭️  स्किप किए गए : {skipped_count}")
        self.log(f"❌ त्रुटियाँ      : {error_count}")
        self.log(f"📊 कुल           : {len(audio_files)}")
        self.log("=" * 54)

        self.status_var.set(
            f"पूर्ण ✔  |  रीनेम: {renamed_count}  |  स्किप: {skipped_count}  |  त्रुटि: {error_count}")

    def _apply_metadata(self, file_path, meta, update_title, add_lyrics=False):
        """Update file tags and embed cover art for various formats"""
        ext = file_path.suffix.lower()
        success = False
        try:
            # 1. Update Tags based on format
            if ext == '.mp3':
                # Use ID3 for maximum reliability
                try:
                    audio = ID3(file_path)
                except Exception:
                    audio = ID3()
                    audio.save(file_path)
                    audio = ID3(file_path)

                if update_title: audio.add(TIT2(encoding=3, text=meta['title']))
                audio.add(TPE1(encoding=3, text=meta['artist']))
                audio.add(TALB(encoding=3, text=meta['album']))
                audio.add(TCON(encoding=3, text=meta['genre']))
                
                # Add Lyrics if requested
                if add_lyrics:
                     query = f"{meta['artist']} {meta['title']}"
                     self.log(f"   📜 Lyrics ढूँढ रहे हैं...")
                     lyrics = metadata_fetcher.fetch_lyrics(query)
                     if lyrics:
                          audio.add(USLT(encoding=3, lang=u'eng', desc=u'desc', text=lyrics))
                          self.log(f"   ✅ Lyrics जोड़ दिए गए")
                
                audio.save()
                success = True

            elif ext == '.flac':
                audio = FLAC(file_path)
                if update_title: audio['title'] = meta['title']
                audio['artist'] = meta['artist']
                audio['album'] = meta['album']
                audio['genre'] = meta['genre']
                
                if add_lyrics:
                     query = f"{meta['artist']} {meta['title']}"
                     self.log(f"   📜 Lyrics ढूँढ रहे हैं...")
                     lyrics = metadata_fetcher.fetch_lyrics(query)
                     if lyrics:
                          audio['lyricist'] = lyrics # Common tag for FLAC
                          audio['lyrics'] = lyrics
                          self.log(f"   ✅ Lyrics जोड़ दिए गए")

                audio.save()
                success = True

            elif ext == '.m4a':
                audio = MP4(file_path)
                if update_title: audio['\xa9nam'] = meta['title']
                audio['\xa9ART'] = meta['artist']
                audio['\xa9alb'] = meta['album']
                audio['\xa9gen'] = meta['genre']
                
                if add_lyrics:
                     query = f"{meta['artist']} {meta['title']}"
                     self.log(f"   📜 Lyrics ढूँढ रहे हैं...")
                     lyrics = metadata_fetcher.fetch_lyrics(query)
                     if lyrics:
                          audio['\xa9lyr'] = lyrics
                          self.log(f"   ✅ Lyrics जोड़ दिए गए")

                audio.save()
                success = True

            elif ext == '.ogg':
                audio = OggVorbis(file_path)
                if update_title: audio['title'] = meta['title']
                audio['artist'] = meta['artist']
                audio['album'] = meta['album']
                audio['genre'] = meta['genre']
                audio.save()
                success = True

            elif ext == '.wav':
                # WAV can handle ID3 tags via mutagen.wave
                audio = WAVE(file_path)
                # Same frames as MP3
                if update_title: audio.add(TIT2(encoding=3, text=meta['title']))
                audio.add(TPE1(encoding=3, text=meta['artist']))
                audio.add(TALB(encoding=3, text=meta['album']))
                audio.add(TCON(encoding=3, text=meta['genre']))
                audio.save()
                success = True

            # 2. Update Cover Art if image was found
            img_data = metadata_fetcher.fetch_cover_art(meta['release_id'])
            if img_data:
                self.log("   🖼️  Cover Art डाउनलोड और सेव कर रहे हैं...")
                if ext == '.mp3' or ext == '.wav':
                    # WAV also uses ID3 for covers via WAVE object
                    if ext == '.wav':
                         audio = WAVE(file_path)
                    else:
                         audio = ID3(file_path)
                    
                    audio.add(APIC(
                        encoding=3, mime='image/jpeg', type=3, 
                        desc=u'Cover', data=img_data
                    ))
                    audio.save()
                elif ext == '.flac':
                    audio = FLAC(file_path)
                    picture = Picture()
                    # Clean up existing pictures to avoid duplicates
                    audio.clear_pictures()
                    picture.data = img_data
                    picture.type = 3
                    picture.mime = 'image/jpeg'
                    audio.add_picture(picture)
                    audio.save()
                elif ext == '.m4a':
                    audio = MP4(file_path)
                    # cover must be MP4Cover object
                    audio['covr'] = [MP4Cover(img_data, imageformat=MP4Cover.FORMAT_JPEG)]
                    audio.save()
                elif ext == '.ogg':
                    # OGG is complex, skip for now or use METADATA_BLOCK_PICTURE
                    pass
                    
        except Exception as e:
            self.log(f"   ❌ Tag update विफल: {e}")
            success = False
        
        return success


if __name__ == "__main__":
    root = tk.Tk()
    app = MP3RenamerGUI(root)
    root.mainloop()
