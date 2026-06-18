from pathlib import Path
import fitz
from docx import Document
def extract_text_from_file(path: str) -> str:
    p=Path(path); suffix=p.suffix.lower()
    if suffix=='.pdf':
        parts=[]
        with fitz.open(path) as doc:
            for page in doc: parts.append(page.get_text())
        return '\n'.join(parts).strip()
    if suffix=='.docx':
        doc=Document(path); return '\n'.join(x.text for x in doc.paragraphs).strip()
    raise ValueError('Unsupported file type')
