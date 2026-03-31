import hashlib
import argparse
import json
import os

def generate_hash(filepath):
    sha256=hashlib.sha256()

    try:
        with open(filepath,"rb") as f:
            while chunk := f.read(4096):
                sha256.update(chunk)

        return sha256.hexdigest()
    except FileNotFoundError:
        print("File not found.")
        return None
    
def save_hash(filepath, hash_value, hash_file="hashes.json"):
    try:
        with open(hash_file, 'r') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    data[filepath] = hash_value

    with open(hash_file, 'w') as f:
        json.dump(data, f, indent=4) # converts python dict to json format


def verify_hash(filepath,hash_file="hashes.json"):
    new_hash=generate_hash(filepath)
    if new_hash is None:
        return
    try:
        with open(hash_file,'r') as f:
            data=json.load(f)

        if filepath not in data:
            print("No stored hash for this file.")
            return
        stored_hash=data[filepath]

        if new_hash == stored_hash:
            print(f"[OK] {filepath} is safe.")
        else:
            print(f"[ALERT] {filepath} is compromised!")

    except FileNotFoundError:
        print("File containing stored hashes not Found")

def process_directory(directory,operation):
    for filename in os.listdir(directory): # gets all items(folder) inside that directory
        filepath=os.path.join(directory,filename) #constructing the correct filepath within the directory (directoryname+filename =file path)
        if os.path.isdir(filepath): #skipping subdirectories
            continue

        if filename == "hashes.json": #skip database file
            continue

        if operation == "generate":
            hash_value = generate_hash(filepath)
            if hash_value:
                save_hash(filepath, hash_value)
                print(f"[GENERATED] {filepath}")

        elif operation == "verify":
            print(f"[CHECKING] {filepath}")
            verify_hash(filepath)

def main():
    parser = argparse.ArgumentParser(description="File Integrity Checker")

    parser.add_argument("operation", choices=['verify', 'generate'],
                        help="Operation to perform")

    parser.add_argument("filepath", nargs='?', help="Path of the file")

    parser.add_argument("--dir", help="Directory path")

    args = parser.parse_args()

    # If directory is provided
    if args.dir:
        process_directory(args.dir, args.operation)

    else:
        # File mode
        if not args.filepath:
            print("Error: File path is required if --dir is not used.")
            return

        if args.operation == "generate":
            hash_value = generate_hash(args.filepath)
            if hash_value:
                save_hash(args.filepath, hash_value)
                print("[OK] Hash generated and stored.")

        elif args.operation == "verify":
            verify_hash(args.filepath)

if __name__=="__main__":
    main()

        