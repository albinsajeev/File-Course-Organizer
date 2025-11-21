# File-Course-Organizer
"Windows file automation utility built with Python &amp; Tkinter. Features recursive directory flattening, regex-based string cleaning, and support for long file paths."

"Downloading video courses often results in a messy folder structure with deep subfolders, redundant filenames (e.g., 001_001_Intro.mp4), and clutter files like .srt and Thumbs.db.

File Course Organizer solves this by automating the cleanup process. It recursively extracts files from subfolders ('flattening'), intelligently renames them to remove clutter while preserving the correct order, and deletes temporary system files.

Built effectively for students and professionals who want to turn a messy download folder into a clean, watchable playlist in one click."

\# File Course Organizer


\*\*Created by Albin Sajeev\*\*


A smart Windows utility to organize downloaded video courses. It flattens messy subfolders, cleans filenames, and sequences videos (1.mp4, 2.mp4...) automatically.


\## 📥 Download

\[Download the latest App (v1.0)](https://github.com/albinsajeev/File-Course-Organizer/releases)


\## 🚀 Features

\* \*\*Subfolder Flattening:\*\* Moves files from deep subfolders to the main folder.

\* \*\*Smart Renaming:\*\* Renames "001\_001\_Intro" to "001\_Intro".

\* \*\*System Cleanup:\*\* Deletes .srt, .vtt, and Thumbs.db files.

\* \*\*Visual Interface:\*\* Includes a progress bar and status log.


\## 🛠 Build Instructions

To run from source:

```bash

pip install pyinstaller

python -m PyInstaller --onefile --noconsole --name "File Course Organizer" course\_organizer.py
