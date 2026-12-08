import os
import shutil

print("===== SMART FILE ORGANIZER =====")

# Folder to organize
folder_path = "TestFiles"

# Get all files and folders
files = os.listdir(folder_path)

# Categorize file extensions
file_types = {"Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],"Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi"],"Audio": [".mp3", ".wav", ".aac"],"Others": []}
# Create category folders inside TestFiles
for folder in file_types:
    folder_path_category = os.path.join(folder_path, folder)

    if not os.path.exists(folder_path_category):
        os.mkdir(folder_path_category)

choice = input("Do you want to organize these files? (yes/no): ")

if choice.lower() != "yes":
    print("Organization cancelled.")
    exit()
# Count moved files
moved_count = 0

# Identify and move files
for file in files:
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        name, extension = os.path.splitext(file)

        category = "Others"

        for folder, extensions in file_types.items():
            if extension.lower() in extensions:
                category = folder
                break

        destination = os.path.join(folder_path, category, file)

        shutil.move(file_path, destination)

        print(file, "moved to", category)

        moved_count += 1

# Display final message
if moved_count == 0:
    print("No files found to organize.")
else:
    print(moved_count, "files organized successfully!")
print("===== ORGANIZATION COMPLETE =====")