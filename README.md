# GG Drive File Downloader

A simple Python project for automatically downloading files from Google Drive to a specified local output directory using the Google Drive API.

## Requirements

* Python 3.x
* A Google Cloud project
* Google Drive API enabled
* OAuth 2.0 credentials for a desktop application

## Step 1: Create Google Cloud Credentials

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project or select an existing project.
3. Go to **APIs & Services → Library**.
4. Search for **Google Drive API** and enable it.
5. Go to **APIs & Services → Credentials**.
6. Select **Create Credentials → OAuth client ID**.
7. For **Application type**, select **Desktop app**.
8. Create the OAuth client.
9. Download the credentials JSON file.

## Step 2: Add the Credentials

Rename the downloaded credentials file to:

```text
credentials.json
```

Then place it in the root directory of this project:

```text
project/
├── credentials.json
├── credential2token.py
├── download.py
└── config.json
```

> **Note:** Do not commit `credentials.json` or the generated token to Git. Add them to `.gitignore`.

## Step 3: Generate the Access Token

Run:

```bash
python credential2token.py
```

The script will authenticate your Google account and generate the required token for accessing Google Drive.

You may need to authorize the application in your browser during the first run.

## Step 4: Configure the Download Settings

Open `config.json` and specify the local output directory and Google Drive file IDs:

```json
{
    "datasets": [
        {
            "output_dir": "/path/to/the/output/directory",
            "file_ids": [
                "file1_id",
                "file2_id",
                "file3_id"
            ]
        }
    ]
}
```

### Configuration

| Field        | Description                                        |
| ------------ | -------------------------------------------------- |
| `datasets`   | List of download configurations                    |
| `output_dir` | Local directory where the files will be downloaded |
| `file_ids`   | List of Google Drive file IDs to download          |

### How to Get a Google Drive File ID

For a Google Drive URL such as:

```text
https://drive.google.com/file/d/1ABCxyz123456/view
```

the file ID is:

```text
1ABCxyz123456
```

Put this ID in the `file_ids` list.

## Step 5: Download the Files

Run:

```bash
python download.py
```

The script will read the configuration from `config.json` and download the specified Google Drive files to their corresponding `output_dir`.

## Example

Suppose you want to download two files to `/data/datasets/my_dataset`:

```json
{
    "datasets": [
        {
            "output_dir": "/data/datasets/my_dataset",
            "file_ids": [
                "1ABCxyz123456",
                "1DEFuvw789012"
            ]
        }
    ]
}
```

Then run:

```bash
python download.py
```

The files will be automatically downloaded to:

```text
/data/datasets/my_dataset/
```

## Project Structure

```text
.
├── credentials.json       # Google OAuth credentials
├── token.json             # Generated authentication token
├── credential2token.py    # Generate Google Drive access token
├── download.py            # Download files from Google Drive
├── config.json            # Download configuration
└── README.md
```

## Security

Do **not** upload the following files to GitHub or other public repositories:

```text
credentials.json
token.json
```

Add them to `.gitignore`:

```gitignore
credentials.json
token.json
```
