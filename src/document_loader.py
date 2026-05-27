from pathlib import Path
from tempfile import NamedTemporaryFile

import fitz
import docx


def load_document_text(uploaded_file) -> str:
    suffix = Path(uploaded_file.name).suffix.lower()

    with NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_file.write(uploaded_file.getvalue())
        temp_path = Path(temp_file.name)

    if suffix == ".pdf":
        return read_pdf(temp_path)
    if suffix == ".docx":
        return read_docx(temp_path)
    if suffix in [".txt", ".md"]:
        return uploaded_file.getvalue().decode("utf-8", errors="ignore")

    raise ValueError(f"未対応のファイル形式です: {suffix}")


def read_pdf(path: Path) -> str:
    text_parts = []

    with fitz.open(path) as pdf:
        for page in pdf:
            text_parts.append(page.get_text())

    return "\n".join(text_parts)


def read_docx(path: Path) -> str:
    document = docx.Document(path)

    paragraphs = [p.text for p in document.paragraphs if p.text.strip()]

    table_texts = []
    for table in document.tables:
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells if cell.text.strip()]
            if cells:
                table_texts.append(" | ".join(cells))

    return "\n".join(paragraphs + table_texts)