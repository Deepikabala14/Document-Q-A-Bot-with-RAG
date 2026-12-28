import csv
import os
import requests

os.makedirs("data/pdfs", exist_ok=True)
with open("data/manifest.csv", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        path = "data/pdfs/" + row["file"]
        if os.path.exists(path):
            print("Already have", row["file"])
            continue
        response = requests.get(row["source_url"], timeout=60)
        response.raise_for_status()
        with open(path, "wb") as pdf:
            pdf.write(response.content)
        print("Downloaded", row["file"])