# Xeno-canto Bird Sounds Downloader

This script downloads bird sound recordings from Xeno-canto for endangered bird species of India.

## Features

- Downloads high-quality (A and B rated) recordings for specified species
- Organizes recordings by species in separate folders
- Supports both common names and scientific names
- Includes logging and download summaries
- Handles rate limiting and connection issues

## Species List

The script currently downloads recordings for these endangered species:

- Forest Owlet (Athene blewitti)
- Steppe Eagle (Aquila nipalensis)
- Pallas's Fish Eagle (Haliaeetus leucoryphus)
- Swamp Grass Babbler (Laticilla cinerascens)
- Banasura Laughingthrush (Montecincla jerdoni)
- Nilgiri Blue Robin (Sholicola major)
- Chestnut-breasted Partridge (Arborophila mandellii)
- Swamp Francolin (Ortygornis gularis)
- Blyth's Tragopan (Tragopan blythii)
- Cheer Pheasant (Catreus wallichii)
- Sarus Crane (Antigone antigone)
- Black-necked Crane (Grus nigricollis)
- Indian Skimmer (Rynchops albicollis)

## Requirements

- Python 3.x
- requests library

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Unix/MacOS: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install requests
   ```

## Usage

1. Activate the virtual environment
2. Run the script:
   ```bash
   python download_xenocanto.py
   ```

The script will:
- Create folders for each species
- Download A and B quality recordings
- Save download logs and summaries in the logs directory

## Output

- Audio files are saved in species-specific folders
- Logs are saved in the `logs` directory
- A JSON summary of downloads is created after completion
