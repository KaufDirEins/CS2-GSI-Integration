import json
import os
import sys

def get_keys(d, prefix=""):
    keys = set()
    for k, v in d.items():
        full_key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict):
            keys.update(get_keys(v, full_key))
        else:
            keys.add(full_key)
    return keys

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    strings_path = os.path.join(base_dir, "custom_components", "cs2ha", "strings.json")
    translations_dir = os.path.join(base_dir, "custom_components", "cs2ha", "translations")

    if not os.path.exists(strings_path):
        print(f"::error::Could not find strings.json at {strings_path}")
        sys.exit(0)

    with open(strings_path, "r", encoding="utf-8") as f:
        master_data = json.load(f)

    master_keys = get_keys(master_data)

    if not os.path.exists(translations_dir):
        print(f"::error::Could not find translations directory at {translations_dir}")
        sys.exit(0)

    missing_count = 0
    
    for filename in os.listdir(translations_dir):
        if not filename.endswith(".json"):
            continue

        file_path = os.path.join(translations_dir, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            try:
                lang_data = json.load(f)
            except json.JSONDecodeError as e:
                print(f"::warning file=custom_components/cs2ha/translations/{filename}::Invalid JSON: {e}")
                continue

        lang_keys = get_keys(lang_data)
        
        missing = master_keys - lang_keys
        
        if missing:
            for k in sorted(missing):
                print(f"::warning file=custom_components/cs2ha/translations/{filename}::Missing translation for key: {k}")
                missing_count += 1
                
    if missing_count == 0:
        print("All translation files are up to date!")
    else:
        print(f"Found {missing_count} missing translations. These are non-fatal warnings.")

if __name__ == "__main__":
    main()
