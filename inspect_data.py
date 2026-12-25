import csv
import glob
import os

for file in glob.glob("*.csv"):

    print("\n----------------------")
    print("FILE:", os.path.basename(file))

    with open(file, "r", encoding="utf-8-sig", newline="") as f:

        reader = csv.DictReader(f)

        print("COLUMNS:", reader.fieldnames)

        print("SAMPLE DATA:")

        for i, row in enumerate(reader):
            if i == 5:
                break
            print(row)