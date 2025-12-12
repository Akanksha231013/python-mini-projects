import os
import shutil

# Folder categories based on file types
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".flv", ".avi", ".mov"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".java", ".cpp", ".html", ".css", ".js"]
}

def organize_files(directory):
    print(f"\nOrganizing files in: {directory}\n")

    # Loop through all files in the directory
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(filename)[1].lower()
        moved = False

        # Check which category the file belongs to
        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                folder_path = os.path.join(directory, folder)

                # Create folder if not exists
                if not os.path.exists(folder_path):
                    os.mkdir(folder_path)

                # Move file to the category folder
                shutil.move(file_path, os.path.join(folder_path, filename))
                print(f"Moved: {filename}  --> {folder}/")
                moved = True
                break

        # Files with unknown extension → put in "Others"
        if not moved:
            other_folder = os.path.join(directory, "Others")
            if not os.path.exists(other_folder):
                os.mkdir(other_folder)
            shutil.move(file_path, os.path.join(other_folder, filename))
            print(f"Moved: {filename}  --> Others/")


def main():
    directory = input("Enter the directory path to organize: ")

    if os.path.isdir(directory):
        organize_files(directory)
        print("\nAll files organized successfully! ✔")
    else:
        print("Invalid directory path. Try again.")


if __name__ == "__main__":
    main()
