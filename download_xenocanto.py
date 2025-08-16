import os
import requests
import time
import json
from datetime import datetime

# List of endangered species of India with their scientific names
species_list = [
    ("Forest Owlet", "Athene blewitti"),
    ("Steppe Eagle", "Aquila nipalensis"),
    ("Pallas's Fish Eagle", "Haliaeetus leucoryphus"),
    ("Swamp Grass Babbler", "Laticilla cinerascens"),
    ("Banasura Laughingthrush", "Montecincla jerdoni"),
    ("Nilgiri Blue Robin", "Sholicola major"),
    ("Chestnut-breasted Partridge", "Arborophila mandellii"),
    ("Swamp Francolin", "Ortygornis gularis"),
    ("Blyth's Tragopan", "Tragopan blythii"),
    ("Cheer Pheasant", "Catreus wallichii"),
    ("Sarus Crane", "Antigone antigone"),
    ("Black-necked Crane", "Grus nigricollis"),
    ("Indian Skimmer", "Rynchops albicollis")
]

# Workspace directory
base_dir = r"e:\dataset-sounds"

# Create logs directory
logs_dir = os.path.join(base_dir, "logs")
os.makedirs(logs_dir, exist_ok=True)

# Log file
log_file = os.path.join(logs_dir, f"download_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")

def log_message(message):
    print(message)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")

# Xeno-canto API endpoint
API_URL = "https://www.xeno-canto.org/api/2/recordings"

# Helper to sanitize folder names
def sanitize(name):
    return name.replace("'", "").replace(" ", "_").replace("/", "-")

# Track downloaded files
downloaded_files = {}

for common_name, scientific_name in species_list:
    log_message(f"\n{'='*50}")
    log_message(f"Processing species: {common_name} ({scientific_name})")
    
    # Create species folder
    folder = os.path.join(base_dir, sanitize(common_name))
    os.makedirs(folder, exist_ok=True)
    
    # Track downloads for this species
    downloaded_files[common_name] = []
    page = 1
    while True:
                # Search for recordings by scientific name
        params = {
            "query": f"{scientific_name} q:A,B"
        }
        log_message(f"Searching with query: {params['query']}")
        try:
            response = requests.get(API_URL, params=params)
            log_message(f"API Response status: {response.status_code}")
            if response.status_code != 200:
                log_message(f"Failed to fetch for {common_name} page {page}")
                break
            
            data = response.json()
            log_message(f"Total recordings found: {data.get('numRecordings', 0)}")
            log_message(f"Total pages: {data.get('numPages', 0)}")
            
            recs = data.get("recordings", [])
        except Exception as e:
            log_message(f"Error fetching data: {str(e)}")
            break
        if not recs:
            break
        for rec in recs:
            quality = rec.get("q", "")
            if quality not in ["A", "B"]:
                continue
            # Get MP3 URL and prepare file path
            file_url = f"https:{rec['file']}" if rec['file'].startswith("//") else rec['file']
            file_path = os.path.join(folder, f"{rec['id']}_{quality}.mp3")
            
            # Skip if we already have this file
            if os.path.exists(file_path):
                continue
            log_message(f"Downloading {os.path.basename(file_path)} for {common_name}")
            try:
                audio = requests.get(file_url, timeout=30)
                if audio.status_code == 200:
                    with open(file_path, "wb") as f:
                        f.write(audio.content)
                    # Verify file was created and has content
                    if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
                        downloaded_files[common_name].append({
                            'id': rec['id'],
                            'filename': os.path.basename(file_path),
                            'quality': quality,
                            'type': 'mp3'
                        })
                        log_message(f"Successfully downloaded: {os.path.basename(file_path)}")
                    else:
                        log_message(f"File download appears incomplete: {os.path.basename(file_path)}")
                else:
                    log_message(f"Failed to download {file_url} - Status code: {audio.status_code}")
            except Exception as e:
                log_message(f"Error downloading {file_url}: {str(e)}")
            time.sleep(1)  # Be polite to the server
        if page >= int(data.get("numPages", 1)):
            break
        page += 1
# Save download summary
summary_file = os.path.join(logs_dir, f"download_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
with open(summary_file, 'w', encoding='utf-8') as f:
    json.dump(downloaded_files, f, indent=2)

# Print final summary
log_message("\nDownload Summary:")
for species, files in downloaded_files.items():
    log_message(f"\n{species}:")
    log_message(f"Total files downloaded: {len(files)}")
    if len(files) > 0:
        wav_count = sum(1 for f in files if f['type'] == 'wav')
        mp3_count = sum(1 for f in files if f['type'] == 'mp3')
        log_message(f"WAV files: {wav_count}")
        log_message(f"MP3 files: {mp3_count}")

log_message("\nDownload complete. Check the logs directory for detailed information.")
