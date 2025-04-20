from logic import read_json_files_from

if __name__ == "__main__":
    result = read_json_files_from('saved_files')
    
    for item in result:
        filename = item['filename']
        content = item['content']

        title = content.get('board_name', 'No title found')
        print(f"{filename}\t: {title}")
