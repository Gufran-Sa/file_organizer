import os
import shutil

# Step 1: Ask user for folder path
folder_path = input("Enter the path of the folder you want to organize: ")

# Check if path exists
if not os.path.exists(folder_path):
    print("Invalid folder path! Please try again.")
    exit()

# Step 2: Scan folder
files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

# Step 3: Organize by file type
for file in files:
    '''
    file_path = os.path.join(folder_path, file)
    # Get file extension
    ext = file.split('.')[-1]
    ext_folder = os.path.join(folder_path, ext.upper())  # Folder name = extension in uppercase

    # Step 4: Create folder if it doesn't exist
    if not os.path.exists(ext_folder):
        os.makedirs(ext_folder)

    # Step 5: Move file
    shutil.move(file_path, os.path.join(ext_folder, file))

    for file in files:
        file_path = os.path.join(folder_path, file)
        ext = file.split('.')[-1]
        ext_folder = os.path.join(folder_path, ext.upper())
        if not os.path.exists(ext_folder):
            os.makedirs(ext_folder)
        destination_path = os.path.join(ext_folder, file)
        print(f"Moving {file_path} → {destination_path}")  # <-- debug print
        shutil.move(file_path, destination_path)
'''
    for file in files:
        file_path = os.path.join(folder_path, file)
        ext = file.split('.')[-1]
        ext_folder = os.path.join(folder_path, ext.upper())
        if not os.path.exists(ext_folder):
            os.makedirs(ext_folder)
        destination_path = os.path.join(ext_folder, file)

        print("Checking source file:", file_path)
        print("Destination path:", destination_path)

        if not os.path.exists(file_path):
            print(f"ERROR: Source file not found: {file_path}")
        else:
            shutil.move(file_path, destination_path)

print("Files organized successfully!")
