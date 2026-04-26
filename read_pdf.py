import PyPDF2

try:
    with open('PORTAFOLIO ACTUALIZADO 2026.pdf', 'rb') as file:
        reader = PyPDF2.PdfReader(file)
        text = ""
        for i, page in enumerate(reader.pages):
            text += f"\n--- Page {i + 1} ---\n"
            extracted = page.extract_text()
            if extracted:
                text += extracted
            
        with open('pdf_content.txt', 'w', encoding='utf-8') as out:
            out.write(text)
        print("Successfully extracted PDF content to pdf_content.txt")
except Exception as e:
    print(f"Error extracting text from PDF: {e}")
