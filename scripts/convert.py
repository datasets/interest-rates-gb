import csv
import datetime

inFilePath = 'archive/data.original.csv'
outFilePath = 'data/data.csv'


def process():
    """Rebuild the whole output from the archive, in date order. Early changes have no day: use the 1st."""
    with open(inFilePath, newline='') as inFile:
        rows = [
            (datetime.datetime.strptime(f"{r['Year']} {r['Month']} {r['Day'] or 1}", '%Y %b %d').date(), r['Rate'])
            for r in csv.DictReader(inFile)
        ]
    rows.sort()
    with open(outFilePath, 'w', newline='') as outFile:
        writer = csv.writer(outFile)
        writer.writerow(['date', 'rate'])
        for date, rate in rows:
            writer.writerow([date.isoformat(), rate])


if __name__ == '__main__':
    process()
