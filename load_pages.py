import csv
from pypdf import PdfReader

def load_pages():
    pages = []
    with open("data/manifest.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            reader = PdfReader("data/pdfs/" + row["file"])
            for number, page in enumerate(reader.pages, start=1):
                text = page.extract_text()
                if len(text.strip()) > 100:
                    # page is a dictionary containing the bank, file, page number, and text of the page
                    pages.append({"bank": row["bank"], "file": row["file"], "page": number, "text": text})
    return pages


if __name__ == "__main__":
    pages = load_pages()
    print("Pages loaded:", len(pages))
    print(pages[0]["bank"], "- page", pages[0]["page"])

    chase = [p for p in pages if p["bank"] == "Chase"]
    print("Chase pages:", len(chase))