import os
import json

def read_json_files_from(folder_name):
    # Build the path relative to the working directory
    target_folder = os.path.join("boards", folder_name)

    json_data_list = []

    if not os.path.exists(target_folder):
        raise FileNotFoundError(f"The folder '{folder_name}' does not exist at {target_folder}.")

    for file in os.listdir(target_folder):
        if file.endswith('.json'):
            # Get the filename without the extension
            filename_without_extension = os.path.splitext(file)[0]
            
            full_file_path = os.path.join(target_folder, file)
            with open(full_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                json_data_list.append({
                    'filename': filename_without_extension,  # Store the filename without the extension
                    'content': data
                })

    return json_data_list
