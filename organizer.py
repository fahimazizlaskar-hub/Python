import os
import shutil

# Folder to organize
folder_path = input("Enter the folder path to organize: ")

# Check if folder exists
if not os.path.exists(folder_path):
    print("❌ Folder does not exist.")
    exit()

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Programs": [".exe", ".msi"],
    "Archives": [".zip", ".rar", ".7z"],
}

print("\nOrganizing files...\n")

# Read all files
for file in os.listdir(folder_path):

    file_path = os.path.join(folder_path, file)

    # Ignore folders
    if os.path.isdir(file_path):
        continue

    extension = os.path.splitext(file)[1].lower()

    moved = False

    # Check category
    for folder_name, extensions in file_types.items():

        if extension in extensions:

            destination_folder = os.path.join(folder_path, folder_name)

            os.makedirs(destination_folder, exist_ok=True)

            shutil.move(file_path, os.path.join(destination_folder, file))

            print(f"Moved: {file} ➜ {folder_name}")

            moved = True
            break

    # Unknown file types
    if not moved:

        others_folder = os.path.join(folder_path, "Others")

        os.makedirs(others_folder, exist_ok=True)

        shutil.move(file_path, os.path.join(others_folder, file))

        print(f"Moved: {file} ➜ Others")

print("\n✅ Organization Complete!")