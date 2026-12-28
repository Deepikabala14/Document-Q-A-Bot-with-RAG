from pypdf import PdfReader
reader = PdfReader("data/capital-one_consumer-cards.pdf")
print("pages:", len(reader.pages))

page = reader.pages[0]
text = page.extract_text()
print(text[:500])