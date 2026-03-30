import hashlib
import argparse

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
    
def save_hash(hash_value,hash_file="stored_hash.txt"):
    with open(hash_file,'w') as f:
        f.write(hash_value)

def verify_hash(filepath,hash_file="stored_hash.txt"):
    new_hash=generate_hash(filepath)
    if new_hash:
        try:
            with open(hash_file,'r') as f:
                stored_hash=f.read()

            if new_hash==stored_hash:
                print("Integrity checked. File is not compromised")
            else:
                print("Hash mismatch . File Compromised")
        except FileNotFoundError:
            print("Stored hash not found")

def main():
    parser=argparse.ArgumentParser(description="File Integrity Checker") #Creates a parser object
    parser.add_argument("operation",choices=['verify','generate'],help="Operation to Perform") #Specifies and names the arguments that our program should accept from the command line
    parser.add_argument("filepath",help="Path of the file")
    args=parser.parse_args()

    if args.operation == "generate":
        hash_value = generate_hash(args.filepath)
        if hash_value:
            save_hash(hash_value)
            print("Hash generated and stored successfully.")

    elif args.operation == "verify":
        verify_hash(args.filepath)

if __name__=="__main__":
    main()

        