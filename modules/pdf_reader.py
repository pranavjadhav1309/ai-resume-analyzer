import pymupdf

MAX_PAGES = 10


class PDFError(Exception):
    """A PDF problem that we can explain to the user."""


def table_rows(table):
    # Turn each table row into one line: "cell | cell | cell"
    rows = []
    for row in table.extract():
        cells = [" ".join((cell or "").split()) or "-" for cell in row]
        if cells:
            rows.append(" | ".join(cells))
    return rows


def page_to_text(page):
    tables = [t for t in page.find_tables().tables
              if t.row_count > 1 and t.col_count > 1]
    added = set()
    output = []

    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            box = pymupdf.Rect(line["bbox"])
            middle = (box.tl + box.br) / 2
            number = next((i for i, t in enumerate(tables)
                           if middle in pymupdf.Rect(t.bbox)), None)
            if number is None:
                output.append("".join(s["text"] for s in line["spans"]))
            elif number not in added:
                added.add(number)
                output.extend(table_rows(tables[number]))

    return "\n".join(output)


def extract_text(file_bytes):
    if b"%PDF" not in file_bytes[:1024]:
        raise PDFError("This is not a valid PDF file.")

    try:
        with pymupdf.open(stream=file_bytes, filetype="pdf") as doc:
            if doc.needs_pass:
                raise PDFError("This PDF is password protected.")
            if doc.page_count > MAX_PAGES:
                raise PDFError(f"Please upload {MAX_PAGES} pages or fewer.")
            text = "\n".join(page_to_text(page) for page in doc)
    except PDFError:
        raise
    except Exception:
        raise PDFError("The PDF could not be read. It may be damaged.")

    if not text.strip():
        raise PDFError("No text found. This may be a scanned PDF.")

    return text.strip()