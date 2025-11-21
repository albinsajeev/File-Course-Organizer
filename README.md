# 📂 File Course Organizer

![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=flat-square&logo=windows)
![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square&logo=python)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**Created by [Albin Sajeev](https://github.com/albinsajeev)**

> **Turn messy course downloads into a clean, watchable playlist in one click.**

---

## 🧐 The Problem
Downloading video courses often results in a nightmare folder structure:
* Deeply nested subfolders (e.g., `Module 1 > Part A > Video`).
* Redundant, messy filenames (e.g., `001_001_Intro_Final_v2.mp4`).
* Clutter files like `.srt` subtitles, `.txt`, and `Thumbs.db` garbage.
* **Windows Path Errors:** Files often fail to copy/move because the path length exceeds 260 characters.

## 💡 The Solution
**File Course Organizer** is a Windows automation utility that recursively flattens directory structures, intelligently sanitizes filenames using Regex, and re-sequences files for perfect playback order. It even handles the Windows Long Path limitation automatically.

---

## 🚀 Key Features

### 1. Smart Flattening
Recursively extracts video files from deep inside subfolders and moves them to the main directory.

### 2. Intelligent Renaming
Instead of just moving files, it cleans them.
* **Before:** `001_001_Introduction to Python (1080p).mp4`
* **After:** `001_Introduction to Python.mp4`
* *Ensures videos play in the correct order (1, 2, 3...) using natural sorting.*

### 3. System Cleanup
Automatically detects and removes non-essential files:
* Subtitle files (`.srt`, `.vtt`)
* System junk (`Thumbs.db`, `desktop.ini`)

### 4. Long Path Support
Built with the Windows `\\?\` prefix logic to bypass the standard 260-character file path limit, preventing crash errors on deep folder structures.

### 5. Visual Dashboard
Includes a GUI with a real-time progress bar and status log, so you know exactly what the script is doing.

---

## 📥 Download
[**Download the latest App (v1.0)**](https://github.com/albinsajeev/File-Course-Organizer/releases)

*No installation required. Portable `.exe` file.*

---

## 🛠 How to Use
1.  **Download** and run `File Course Organizer.exe`.
    * *Note: If you see a "Windows protected your PC" warning, click "More Info" -> "Run Anyway". (This is normal for open-source apps).*
2.  Click **"Select Course Folder"**.
3.  Choose the main folder containing the messy subfolders.
4.  Watch the progress bar as it cleans and organizes your files!

---

## 👨‍💻 For Developers (Build from Source)
If you want to modify the code or build it yourself:

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Clone the repository
git clone [https://github.com/albinsajeev/File-Course-Organizer.git](https://github.com/albinsajeev/File-Course-Organizer.git)

# 3. Build the .exe
python -m PyInstaller --onefile --noconsole --name "File Course Organizer" course_organizer.py
