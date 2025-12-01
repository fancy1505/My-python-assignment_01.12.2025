import os
import shutil
import sys
from datetime import datetime
def backup_files(source_dir, dest_dir):
    """
    Copies files from source_dir to dest_dir.
    If a file already exists in the destination, append a timestamp.
    """

    # Validate source and destination
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory does not exist: {source_dir}")
        return

    if not os.path.isdir(dest_dir):
        print(f"Error: Destination directory does not exist: {dest_dir}")
        return

    try:
        for filename in os.listdir(source_dir):
            src_path = os.path.join(source_dir, filename)

            # Skip directories; only back up files
            if os.path.isdir(src_path):
                continue

            dest_path = os.path.join(dest_dir, filename)

            # If file exists, append timestamp
            if os.path.exists(dest_path):
                name, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_filename = f"{name}_{timestamp}{ext}"
                dest_path = os.path.join(dest_dir, new_filename)
                print(f"File exists. Renaming to: {new_filename}")

            # Copy file
            shutil.copy2(src_path, dest_path)
            print(f"Backed up: {filename}")

        print("\nBackup completed successfully.")

    except Exception as e:
        print(f"An error occurred during backup: {e}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python backup.py <source_dir> <destination_dir>")
        return

    source_dir = sys.argv[1]
    dest_dir = sys.argv[2]

    backup_files(source_dir, dest_dir)

if __name__ == "__main__":
    main()
    