import pymupdf

# 1. Not really a PDF
with open("fake.pdf", "w") as f:
    f.write("hello")

# 2. A PDF with no text
doc = pymupdf.open()
doc.new_page()
doc.save("blank.pdf")

# 3. A password-protected PDF
doc.save("locked.pdf", encryption=pymupdf.PDF_ENCRYPT_AES_256,
         user_pw="1234", owner_pw="1234")

# 4. A file larger than 5 MB
with open("big.pdf", "wb") as f:
    f.write(b"%PDF" + b"0" * 6_000_000)

print("Test files created")