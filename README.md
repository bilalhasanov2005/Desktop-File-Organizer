# Desktop File Organizer

Desktop File Organizer is a simple Python project that automatically sorts files in a selected folder into categorized subfolders based on their file type.

## Features

- Organizes files by extension
- Creates folders automatically for each category
- Supports categories such as Images, Documents, Videos, Audio, Archives, and Code
- Prevents overwriting by renaming duplicate files
- Generates a log file showing which files were moved

## Technologies Used

- Python
- pathlib
- shutil

## How It Works

The program scans all files in the target folder, checks their extensions, assigns them to a category, creates the required folder if it does not already exist, and moves the files there safely.

## File Categories

The default categories included are:

- Images
- Documents
- Videos
- Audio
- Archives
- Code
- Others

You can edit the file extensions in the script to customize these categories.

## How to Run

1. Make sure Python is installed on your computer.
2. Save the script as `desktop_organizer.py`.
3. Open the terminal in the project folder.
4. Run the script:

```bash
python desktop_organizer.py