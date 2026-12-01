import time
from pathlib import Path
import requests 

YEARS = [i for i in range(2012, 2026)]
SEASON_CODES = [f"{year%100}{(year+1)%100}" for year in YEARS]

BASE_URL = "https://football-data.co.uk/mmz4281/{season}/E0.csv"

DATA_DIR = Path('data')

def download_season(code: str) -> bool:
    csv_path = DATA_DIR / f"E0_{code}.csv"
    if(csv_path.exists()):
        return False

    url = BASE_URL.format(season=code)
    r = requests.get(url, timeout=20)
    r.raise_for_status()

    csv_path.write_bytes(r.content)
    return True



def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    downloaded = 0 
    skipped = 0
    for season in SEASON_CODES:
        if download_season(season):
            downloaded+=1
            print(f"Downloaded season {season[:2]}/{season[2:]}")
            time.sleep(1)
        else:
            skipped+=1
            print(f"Skipped season {season[:2]}/{season[2:]}")
    print(f"Downloaded: {downloaded}, Skipped: {skipped}")

if __name__ == "__main__":
    main()