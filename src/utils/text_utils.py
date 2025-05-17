import json

def chunk_text(text, chunk_size=400000):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

def read_file(file):
    with open(file, 'r', encoding='utf-8') as f:
        return f.read()

def read_jsonl(in_file: str):
    data = []
    with open(in_file, 'r', encoding='utf-8') as f:
        for line in f:
            data.append(json.loads(line))
    return data

def write_file(data, out_file, open_mode='w', delim=' '):
    if isinstance(data, list):
        data = delim.join(data)
    elif isinstance(data, str):
        pass
    else:
        print(f'invalid data: {data}')
        return
    
    with open(out_file, open_mode, encoding='utf-8') as f:
        f.write(data)