import os
import json

from tqdm import tqdm 

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload


SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly"
]


def load_config(config_file="config.json"):
    with open(config_file, "r", encoding="utf-8") as f:
        return json.load(f)


def download_file(file_id, output_dir):
    creds = Credentials.from_authorized_user_file(
        "token.json",
        SCOPES
    )

    service = build("drive", "v3", credentials=creds)

    # Get original filename from Google Drive
    metadata = service.files().get(
        fileId=file_id,
        fields="name,mimeType"
    ).execute()

    filename = metadata["name"]
    total_size = int(metadata.get("size", 0))

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, filename)

    print(f"Downloading: {filename}\n")
    print(f"Output: {output_path}\n")

    request = service.files().get_media(
        fileId=file_id
    )

    with open(output_path, "wb") as f:
        downloader = MediaIoBaseDownload(f, request)

        with tqdm(
            total=100,
            desc=filename,
            unit="%"
        ) as pbar:

            done = False
            last_progress = 0

            while not done:
                status, done = downloader.next_chunk()

                if status:
                    progress = int(status.progress() * 100)

                    pbar.update(progress - last_progress)
                    last_progress = progress

    print(f"Saved: {output_path}")


if __name__ == "__main__":
    config = load_config()

    datasets = config["datasets"]

    for dataset in datasets:
        file_ids = dataset["file_ids"]
        output_dir = dataset["output_dir"]

        for file_id in file_ids:
            download_file(
                file_id=file_id,
                output_dir=output_dir
            )
