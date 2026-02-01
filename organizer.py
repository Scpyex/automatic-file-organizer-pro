import os
import json
from datetime import datetime

FILES_FOLDER = "files"
LOG_FILE = "log.txt"
CONFIG_FILE = "config.json"
OTHERS_FOLDER = "Others"

def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"[{datetime.now()}] {message}\n")

def organize_files():
    if not os.path.exists(FILES_FOLDER):
        os.makedirs(FILES_FOLDER)
        print("Folder 'files' created. Add files and run again.")
        return

    config = load_config()
    files = os.listdir(FILES_FOLDER)

    for filename in files:
        file_path = os.path.join(FILES_FOLDER, filename)

        if not os.path.isfile(file_path):
            continue

        moved = False
        extension = os.path.splitext(filename)[1].lower()

        for folder, extensions in config.items():
            if extension in extensions:
                target_folder = os.path.join(FILES_FOLDER, folder)
                os.makedirs(target_folder, exist_ok=True)

                new_path = os.path.join(target_folder, filename)

                if not os.path.exists(new_path):
                    os.rename(file_path, new_path)
                    log_action(f"Moved {filename} to {folder}")
                moved = True
                break

        if not moved:
            others_path = os.path.join(FILES_FOLDER, OTHERS_FOLDER)
            os.makedirs(others_path, exist_ok=True)
            os.rename(file_path, os.path.join(others_path, filename))
            log_action(f"Moved {filename} to Others")

    print("Files organized successfully.")

if __name__ == "__main__":
    organize_files()
