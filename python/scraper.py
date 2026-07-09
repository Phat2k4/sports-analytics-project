import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://example-sports-site.com/stats"

def scrape_player_stats(season: str) -> pd.DataFrame:
    url = f"{BASE_URL}/{season}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table", {"id": "player-stats"})
    rows = []
    for tr in table.find_all("tr")[1:]:
        cells = [td.text.strip() for td in tr.find_all("td")]
        if cells:
            rows.append(cells)
    columns = ["name", "team", "position", "games", "points", "assists", "rebounds", "minutes"]
    return pd.DataFrame(rows, columns=columns)

def main():
    seasons = ["2022-23", "2023-24", "2024-25"]
    all_data = []
    for season in seasons:
        print(f"Scraping season: {season}")
        df = scrape_player_stats(season)
        df["season"] = season
        all_data.append(df)
        time.sleep(1)
    combined = pd.concat(all_data, ignore_index=True)
    combined.to_csv("data/raw_data.csv", index=False)
    print(f"Saved {len(combined)} rows to data/raw_data.csv")

if __name__ == "__main__":
    main()
