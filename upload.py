# upload.py
import os, sys
from library import s3, R2_BUCKET

def upload_folder(local_dir):
    base = os.path.dirname(os.path.abspath(local_dir))
    for root, _, files in os.walk(local_dir):
        for name in files:
            if not name.lower().endswith(".mp3"):
                continue
            path = os.path.join(root, name)
            key = os.path.relpath(path, base).replace(os.sep, "/")
            print(f"uploading {key}")
            s3.upload_file(path, R2_BUCKET, key,
                           ExtraArgs={"ContentType": "audio/mpeg"})

if __name__ == "__main__":
    upload_folder(sys.argv[1])