# 🎵 MP3 Renamer

एक शक्तिशाली Python प्रोग्राम जो ऑडियो फाइलों को उनके मेटाडाटा title से स्वचालित रूप से रीनेम करता है।

## 🎯 विशेषताएं

- ✅ MP3, FLAC, OGG, WAV, M4A सभी फॉर्मेट सपोर्ट करता है
- ✅ मेटाडाटा से title निकालता है
- ✅ Invalid characters को हटाता है
- ✅ Dry-run mode में पहले देख सकते हैं क्या होगा
- ✅ त्रुटि हैंडलिंग
- ✅ GUI और Command-Line दोनों versions
- ✅ हिंदी के साथ पूरी तरह काम करता है
- ✅ Windows EXE के रूप में उपलब्ध

## 📋 आवश्यकताएं

- Python 3.6+
- mutagen library
- (EXE के लिए कुछ भी चाहिए नहीं!)

## 🚀 इंस्टॉलेशन & उपयोग

### 🎯 विकल्प 1: EXE फाइल (Windows) - सबसे आसान! ⭐

**कोई installation की जरूरत नहीं! बस यह करें:**

1. `dist/MP3 Renamer.exe` को डबल-क्लिक करें
2. या `Launch GUI.bat` को चलाएं

बस इतना ही! 🎉

### 📝 विकल्प 2: Python Scripts

#### Step 1: Dependencies इंस्टॉल करें

```bash
pip install -r requirements.txt
```

या मैनुअली:

```bash
pip install mutagen
```

#### Step 2: GUI को चलाएं (Python के साथ)

```bash
python mp3_renamer_gui.py
```

#### Step 3: Command-Line Version

```bash
python mp3_renamer.py
python mp3_renamer.py "C:\path\to\music"
python mp3_renamer.py "path" --dry-run
```

## 💡 उपयोग

### विकल्प 1: करंट फोल्डर में चलाएं

```bash
python mp3_renamer.py
```

### विकल्प 2: किसी विशेष फोल्डर को टार्गेट करें

```bash
python mp3_renamer.py "C:\path\to\music\folder"
```

### विकल्प 3: Dry-run mode (देखें क्या होगा, बदलें नहीं)

```bash
python mp3_renamer.py --dry-run
python mp3_renamer.py "path" --dry-run
python mp3_renamer.py "path" -d
```

## � उदाहरण

### GUI Version (EXE)

बस `MP3 Renamer.exe` को खोलें:

```
1. 📁 फोल्डर चुनें
2. ⚙️ Options सेट करें:
   - Dry Run checkbox (वैकल्पिक)
   - विस्तृत जानकारी (optional)
3. ✅ "शुरू करें" बटन दबाएं
4. 📋 लॉग में सभी कार्य देखें
```

### Command Line Version

**फोल्डर में ये फाइलें हैं:**
```
track_01.mp3 (Title metadata: "नमस्ते दुनिया")
song.mp3 (Title metadata: "My Favorite Song")
```

**प्रोग्राम चलाने के बाद:**
```
नमस्ते दुनिया.mp3
My Favorite Song.mp3
```

## ⚙️ यह कैसे काम करता है?

1. फोल्डर में सभी ऑडियो फाइलें खोजता है
2. प्रत्येक फाइल की मेटाडाटा पढ़ता है
3. Title फील्ड निकालता है
4. फाइल को नया नाम देता है
5. अगर फाइल पहले से मौजूद है तो स्किप करता है
6. सबकुछ लॉग करता है

## 🛡️ सुरक्षा

- फाइलों को रीनेम करने से पहले --dry-run से चेक करें
- अगर same name की फाइल है तो नहीं बदली जाती
- अगर title नहीं मिले तो फाइल नहीं बदली जाती

## 🐛 troubleshooting

### "No module named 'mutagen'" Error

```bash
pip install mutagen
```

### "UnicodeDecodeError" 

यह आमतौर पर फाइल encoding से संबंधित है। फाइल को सही तरीके से save करना चाहिए।

### कुछ फाइलें रीनेम नहीं हो रहीं?

- सुनिश्चित करें कि फाइल में title metadata है
- `--dry-run` से देखें कि क्या हो रहा है

## 📧 Support

अगर कोई समस्या हो तो check करें:
1. Metadata सही है या नहीं (`mediainfo` या `MediaInfo` से check करें)
2. फाइलों को read/write permissions हैं
3. Python version 3.6+ है

---

**बनाया गया:** 2026
