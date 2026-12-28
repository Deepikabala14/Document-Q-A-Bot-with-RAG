### a full page covers many topics, so it's a blurry match for a specific question. Smaller pieces match more precisely and give the AI less to read. 
### The risk is cutting a clause in half, so each chunk repeats the end of the one before it. That repeat is the overlap.

from load_pages import load_pages

def chunk_pages(pages, size=1000, overlap=200):
    chunks = []
    #page is a dictionary containing the bank, file, page number, and text of the page
    for page in pages:
        # Extract the text from the current page
        text = page["text"]
        start = 0
        while start < len(text):
            piece = text[start:start + size]
            chunks.append({"bank": page["bank"], "file": page["file"], "page": page["page"], "text": piece})
            start = start + size - overlap
    return chunks

if __name__ == "__main__":
    # Load all pages from the PDFs listed in the manifest file
    pages = load_pages()
    # Chunk the pages into smaller pieces with overlap to preserve context
    chunks = chunk_pages(pages)
    #chunks = chunk_pages(pages, overlap=0)
    print("Chunks:", len(chunks))
    print("END OF CHUNK 1:", chunks[0]["text"][-200:])
    print("START OF CHUNK 2:", chunks[1]["text"][:200])



