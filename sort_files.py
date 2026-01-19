import os, shutil
from pathlib import Path

# Global Variables
#-----------------------------------------------------------
PATH_DOWNLOADS = Path.home() / 'Downloads' 

# Define sorting rules
#------------------------------------------------------------------
CATEGORIES = {
    '_Images'     : ['jpg', 'jpeg', 'png'],
    '_GIF'        : ['gif'],
    '_Videos'     : ['mp4', 'mkv', 'avi', 'mov'],
    '_Docs'       : ['pdf', 'docx', 'txt'],
    '_ZIPs'       : ['zip', 'rar', '7z'],
    '_Installers' : ['exe', 'msi'],
    '_Code'       : ['py', 'js', 'html', 'css', 'md'],
    '_Data'       : ['csv', 'xlsx'],
    '_Design'     : ['fig','psd','svg'],
    '_Subtitles'  : ['vtt'],  
}

# Functions
#-------------------------------------------------------
def get_file_cat(filename):
    """ Find Sorting Folder by name.
    :param filename: Filename Inside of downloads folder
    :return: Name of Sorting Folder
    """
    # ignore Sorting Folders (so we don't move the folders into themselves)
    if filename.startswith('_'):
        return None

    # Create full path to check if it's a folder or file
    filepath = os.path.join(PATH_DOWNLOADS, filename)

    # Check if it is a directory/Folder
    if os.path.isdir(filepath): 
        return '_Folders'
    
    # Check File Extensions
    else:
        # Looking for Category
        for cat, list_keywords in CATEGORIES.items():
            for keyword in list_keywords:
                if filename.lower().endswith(keyword.lower()):
                    return cat
        
        # If no match found
        print(f'Not Supported. File: ({filename}) (Placed in _Others)')
        return '_Others'
    
# Read all files
#-------------------------------------------------------
def sort_downloads():
    # Placeholders
    count, fails = 0, 0
    failed_msgs = []

    all_files = os.listdir(PATH_DOWNLOADS)
    folders = [f for f in all_files if os.path.isdir(os.path.join(PATH_DOWNLOADS,f)) and not f.startswith('_')]
    files = [f for f in all_files if not os.path.isdir(os.path.join(PATH_DOWNLOADS,f))]
    
    # Report to console
    print('-'*40)
    print('Scanning Downloads Folder...')
    print(f'Folders Found: {len(folders)} (Moved to _Folders)') # Fixed: Text updated to match logic

    if files:
        print(f'Files Found: {len(files)}')
        print('\n-----------------Sorting:---------------------')
    else:
        print('Files Found: 0.')
        print('\n Nothing to sort here...')


    for file in os.listdir(PATH_DOWNLOADS):
        # Get File Category (Based on rules)
        dir_name = get_file_cat(file)
        
        # Only process if a category was found (and it's not None)
        if dir_name:
            # Create Sorting Folders
            dir_filepath = os.path.join(PATH_DOWNLOADS, dir_name)
            if not os.path.exists(dir_filepath):
                os.makedirs(dir_filepath)
        
            # Define Old/New Paths
            old_path = os.path.join(PATH_DOWNLOADS, file)
            new_path = os.path.join(PATH_DOWNLOADS, dir_name, file)

            # Move files
            try:
                shutil.move(old_path, new_path)
                print(f'Moved: {dir_name}/{file}')
                count += 1
            except Exception as e:
                failed_msgs.append(f'Error moving {dir_name}/{file} - {e}')
                fails += 1
    
    if count:
        print(f'\n Successfully sorted {count} files.')
    
    if fails:
        print('-'* 40)
        print(f'Failed to sort {fails} Files.')
        # Fixed: Variable name changed from failed_files to failed_msgs
        for msg in failed_msgs: 
            print(msg)                

# Main
if __name__ == '__main__':
    sort_downloads()