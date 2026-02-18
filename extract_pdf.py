from pypdf import PdfReader
import sys

try:
    reader = PdfReader("in4640_assignment_02.pdf")
    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"
    print(full_text)
except Exception as e:
    print(f"Error reading PDF: {e}")
