import json

def get_base_key(path):
    """Extracts the last part of the path and cleans it."""
    parts = [p for p in path.split('/') if p]
    key = parts[-1] if parts else "root"
    return key.replace('-', '_')

def extract_api_keys(data):
    """Recursively finds all keys starting with /api."""
    matches = []
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(key, str) and key.startswith("/api"):
                matches.append(key)
            matches.extend(extract_api_keys(value))
    elif isinstance(data, list):
        for item in data:
            matches.extend(extract_api_keys(item))
    return matches

# --- Configuration ---
input_file = './src/openapi.json'
output_file = './src/extracted_paths.json'

try:
    with open(input_file, 'r') as f:
        json_data = json.load(f)
    
    # Get all paths (preserving duplicates if they exist in the source)
    raw_paths = extract_api_keys(json_data)
    # Ensure uniqueness of the full paths themselves
    unique_full_paths = sorted(list(set(raw_paths)))
    
    endpoints_dict = {}
    
    for path in unique_full_paths:
        base_key = get_base_key(path)
        final_key = base_key
        
        # If the key already exists, add a numeric suffix to prevent overwriting
        counter = 1
        while final_key in endpoints_dict:
            final_key = f"{base_key}_{counter}"
            counter += 1
            
        endpoints_dict[final_key] = path

    output_data = {
        "count": len(endpoints_dict),
        "endpoints": endpoints_dict
    }
    
    with open(output_file, 'w') as f:
        json.dump(output_data, f, indent=4)
        
    print(f"Success! {len(endpoints_dict)} unique endpoints preserved.")

except FileNotFoundError:
    print(f"Error: {input_file} not found.")