from pathlib import Path
import shutil

TARGET_FOLDER = Path.home() / "Desktop"
LOG_FILE = TARGET_FOLDER / "organizer_log.txt"

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".java", ".cpp", ".js", ".html", ".css"],
}

def get_category(extension):
    for category, extensions in  FILE_CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Others"

def move_file_safely(file_path, destination_folder):
    destination_folder.mkdir(exist_ok=True)
    new_path = destination_folder / file_path.name

    counter = 1
    while new_path.exists():
        new_path = destination_folder / f"{file_path.stem}_{counter}{file_path.suffix}"

    shutil.move(str(file_path), str(new_path))
    return new_path

def organize_folder(folder):
    moved_files = []

    for item in folder.iterdir():
        if item.is_file() and item.name != LOG_FILE.name:
            category = get_category(item.suffix)
            destination = folder / category
            new_path = move_file_safely(item, destination)
            moved_files.append(f"{item.name} moved to {new_path.parent.name}/{new_path.name}")
    
    with open(LOG_FILE, "w", encoding="utf-8") as log:
        log.write("Desktop Organizxer Log\n")
        for entry in moved_files:
            log.write(entry + "\n")
    
    print("Organization complete.")
    print(f"Log saved to {LOG_FILE}")


if __name__ == "__main__":
    organize_folder(TARGET_FOLDER)