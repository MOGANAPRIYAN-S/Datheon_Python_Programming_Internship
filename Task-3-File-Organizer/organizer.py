import os
import shutil

source_folder = "Test-Files"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Code": [".py", ".java", ".html", ".css"],
    "Archives": [".zip", ".rar"]
}

print("===================================")
print("     AUTOMATED FILE ORGANIZER")
print("===================================")

for folder in file_types:
    os.makedirs(os.path.join(source_folder, folder), exist_ok=True)
    moved_count = 0
for filename in os.listdir(source_folder):

    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):

        extension = os.path.splitext(filename)[1].lower()
        moved = False

        for folder, extensions in file_types.items():

            if extension in extensions:

                destination = os.path.join(source_folder, folder, filename)

                try:
                    base, ext = os.path.splitext(filename)
                    counter = 1

                    while os.path.exists(destination):
                        new_name = f"{base}_{counter}{ext}"
                        destination = os.path.join(
                            source_folder, folder, new_name
                        )
                        counter += 1

                    shutil.move(file_path, destination)
                    moved_count += 1
                    print(filename, "->", folder)
                    moved = True
                    break

                except PermissionError:
                    print("Permission denied:", filename)

                except OSError as error:
                    print("Error moving", filename, ":", error)

        if not moved:
            print(filename, "-> Unknown file type (not moved)")

print("\nFile organization completed!")
print("Total files relocated:", moved_count)
print("Organization summary generated successfully!")