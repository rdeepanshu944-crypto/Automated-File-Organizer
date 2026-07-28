import os
import shutil

# 2. Extended Categories
FILE_CATEGORIES = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx'],
    'Videos': ['.mp4', '.mkv', '.avi', '.mov'],
    'Audio': ['.mp3', '.wav', '.aac'],
    'Archives': ['.zip', '.rar', '.7z'], # New Category
    'Programs': ['.exe', '.py', '.cpp'], # New Category
    'Others': []
}

def get_category(file_extension):
    """Check which category the file belongs to"""
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension in extensions:
            return category
    return 'Others'

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Error: Folder path does not exist!")
        return
    
    count = 0 # for summary
    
    # Loop through all files in the folder
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        # Skip if it is a folder
        if os.path.isdir(file_path):
            continue
        
        # Get file extension
        file_extension = os.path.splitext(filename)[1].lower()
        category = get_category(file_extension)
        
        # Create category folder if not exists
        category_folder = os.path.join(folder_path, category)
        if not os.path.exists(category_folder):
            os.makedirs(category_folder)
        
        # New path for the file
        new_path = os.path.join(category_folder, filename)
        
        # 3. Duplicate File Handling
        if os.path.exists(new_path):
            name, ext = os.path.splitext(filename)
            new_path = os.path.join(category_folder, name + "_copy" + ext)
        
        # Move the file
        shutil.move(file_path, new_path)
        count += 1
        print(f"Moved: {filename} -> {category}")
    
    # 4. Summary Report
    print(f"\n✅ Total {count} files organized successfully!")

def main():
    print("=== Automated File Organizer - Week 4 ===")
    # 1. User Input Feature
    folder_path = input("Enter the folder path to organize: ")
    organize_files(folder_path)

if __name__ == "__main__":
    main()