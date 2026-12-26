import csv
import datetime
import requests
from bs4 import BeautifulSoup

CSV_FILE = "./archive/data.original.csv"
URL = "https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp"

def get_latest_date(csv_file):
    """Date of the last change in the archive file (Year, Day, Month, Rate; every row has its year)."""
    with open(csv_file, newline='') as file:
        return max(
            datetime.datetime.strptime(f"{row['Year']} {row['Month']} {row['Day'] or 1}", "%Y %b %d").date()
            for row in csv.DictReader(file)
        )

def scrape_interest_rates(start_date):
    """Scrapes Bank of England interest rate data from the given start date."""
    headers = {
        "User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
    }
    response = requests.get(URL, headers=headers, timeout=60)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    new_data = []
    parsed = 0
    rows = soup.find_all("tr")[1:]  # Skip header row

    for row in rows:
        cols = row.find_all("td")
        if len(cols) < 2:
            continue

        date_str = cols[0].text.strip()
        rate_str = cols[1].text.strip()

        try:
            # Adjust date parsing for format: '05 Feb 09'
            date_obj = datetime.datetime.strptime(date_str, "%d %b %y").date()
            rate = float(rate_str.replace("%", ""))  # Convert to decimal

            parsed += 1
            if date_obj > start_date:
                new_data.append((date_obj, rate))
        except ValueError:
            continue  # Skip invalid rows

    if not parsed:
        raise RuntimeError("No rates found on the Bank of England page: has its layout changed?")

    # Oldest first, by full date
    return sorted(new_data)

def append_to_csv(csv_file, data):
    """Appends new changes to the archive file."""
    with open(csv_file, 'a', newline='') as file:
        writer = csv.writer(file, lineterminator='\n')
        for date, rate in data:
            writer.writerow([date.year, date.day, date.strftime("%b"), rate])


if __name__ == "__main__":
    latest_date = get_latest_date(CSV_FILE)
    print(f"Latest date in CSV: {latest_date}")

    new_rates = scrape_interest_rates(latest_date)
    
    if new_rates:
        append_to_csv(CSV_FILE, new_rates)
        print(f"Added {len(new_rates)} new entries to {CSV_FILE}.")
    else:
        print("No new data found.")