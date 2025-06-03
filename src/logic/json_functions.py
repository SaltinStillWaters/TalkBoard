import json
import shutil
import sys
from pathlib import Path
from PyQt5.QtWidgets import QMessageBox

root_dir = Path(sys.executable).parent if hasattr(sys, 'frozen') else None

def read_json_files_from(folder_name):
    # Build the path relative to the working directory
    if root_dir is not None:
        target_folder = root_dir / "boards" / folder_name
    else:
        target_folder = Path("boards") / folder_name

    json_data_list = []

    target_folder.mkdir(parents=True, exist_ok=True)

    if not target_folder.exists() or not target_folder.is_dir():
        raise FileNotFoundError(f"The folder '{folder_name}' does not exist at {target_folder}.")

    for file in target_folder.iterdir():
        if file.suffix.lower() == '.json' and file.is_file():
            filename_without_extension = file.stem
            
            with file.open('r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    json_data_list.append({
                        'filename': filename_without_extension,  # Store the filename without the extension
                        'date_created': data['date_created'],
                        'date_modified': data['date_modified']
                    })
                except Exception as e:
                    print(f"Error reading {file.name}: {e}")
                    raise ValueError(f"Could not read JSON file {file.name}. It may be corrupted or empty.")

    return json_data_list

def change_board_name(folder_name, filename, new_name):
    if root_dir is not None:
        folder_path = root_dir / "boards" / folder_name
    else:
        folder_path = Path("boards") / folder_name
        
    if not folder_path.exists():
        folder_path.mkdir(parents=True, exist_ok=True)
        return False
    old_file_path = folder_path / f"{filename}.json"
    new_file_path = folder_path / f"{new_name}.json"

    if not old_file_path.exists():
        print(f"File not found: {old_file_path}")
        return False

    if new_file_path.exists():
        print(f"A file named {new_name}.json already exists.")
        return False

    try:
        old_file_path.rename(new_file_path)
        print(f"File renamed successfully: {filename}.json -> {new_name}.json")
        return True
    except Exception as e:
        print(f"Error renaming file: {e}")
        return False

def move_json_file(folder_name, filename, destination_folder):
    if root_dir is not None:
        json_file_path = root_dir / "boards" / folder_name / f"{filename}.json"
        destination_path = root_dir / "boards" / destination_folder / f"{filename}.json"
    else:
        json_file_path = Path("boards") / folder_name / f"{filename}.json"
        destination_path = Path("boards") / destination_folder / f"{filename}.json"

    destination_path.parent.mkdir(parents=True, exist_ok=True)

    if not json_file_path.exists():
        print("JSON file does not exist.")
        return
    
    if destination_path.exists():
        reply = QMessageBox.question(
            None, "Overwrite?",
            "A board with this name already exists. Overwrite it?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return  # cancel restore

    try:
        shutil.move(str(json_file_path), str(destination_path))
        print(f"Moved JSON file to: {destination_path}")
    except Exception as e:
        print("Failed to move JSON file:", e)

def delete_json_file(folder_name, filename):
    if root_dir is not None:
        json_file_path = root_dir / "boards" / folder_name / f"{filename}.json"
    else:
        json_file_path = Path("boards") / folder_name / f"{filename}.json"

    if json_file_path.exists() and json_file_path.is_file():
        json_file_path.unlink()
        print("JSON file deleted permanently.")
    else:
        print("JSON file does not exist.")

def delete_all_json_files(folder_name):
    if root_dir is not None:
        folder_path = root_dir / "boards" / folder_name
    else:
        folder_path = Path("boards") / folder_name

    if not folder_path.exists() or not folder_path.is_dir():
        print("Folder does not exist.")
        return

    for filename in folder_path.iterdir():
        if filename.suffix.lower() == '.json' and filename.is_file():
            filename.unlink()

    print("All JSON files deleted permanently from", folder_name)

def restore_all_json_files(origin_folder, destination_folder):
    if root_dir is not None:
        origin_path = root_dir / "boards" / origin_folder
        destination_path = root_dir / "boards" / destination_folder
    else:
        origin_path = Path("boards") / origin_folder
        destination_path = Path("boards") / destination_folder

    if not origin_path.exists() or not destination_path.exists():
        print("One or both folders do not exist.")
        return

    for file in origin_path.iterdir():
        if file.suffix.lower() == ".json" and file.is_file():
            shutil.move(str(file), str(destination_path / file.name))

    print("All JSON files restored from", origin_folder, "to", destination_folder)
    
def update_json_file(filename, field, new_data, folder_name = ''):
    if root_dir is not None:
        json_file_path = root_dir / folder_name / f"{filename}.json" if folder_name else root_dir / f"{filename}.json"
    else:
        json_file_path = Path(folder_name) / f"{filename}.json" if folder_name else Path(f"{filename}.json")
    
    try:
        with json_file_path.open('r+', encoding='utf-8') as f:
            try:
                print('Updating JSON file:', json_file_path)
                f.seek(0)
                data = json.load(f)
                f.seek(0)
                f.truncate(0)
                data[field] = new_data
                json.dump(data, f, indent=4)
            except:
                raise Exception('JSON file might be corrupted or empty.')
    except Exception as e:
        print(e)
        data = {field: new_data}
        with json_file_path.open('w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)