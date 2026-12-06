# upload.py
import os, sys
from library import s3, R2_BUCKET

def upload_folder(local_dir):
    if not os.path.isdir(local_dir):
        sys.exit(f"error: '{local_dir}' is not a directory (cwd: {os.getcwd()})")

    base = os.path.dirname(os.path.abspath(local_dir))
    uploaded, skipped = 0, []

    for root, _, files in os.walk(local_dir):
        for name in files:
            if not name.lower().endswith(".mp3"):
                skipped.append(name)
                continue
            path = os.path.join(root, name)
            key = os.path.relpath(path, base).replace(os.sep, "/")
            print(f"uploading {key}")
            s3.upload_file(path, R2_BUCKET, key,
                           ExtraArgs={"ContentType": "audio/mpeg"})
            uploaded += 1

    print(f"\ndone: {uploaded} uploaded, {len(skipped)} skipped")
    if skipped:
        print("skipped (not .mp3):", ", ".join(skipped[:10]))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python upload.py <folder>")
    upload_folder(sys.argv[1])