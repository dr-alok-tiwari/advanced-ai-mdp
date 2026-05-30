
from utils.report_generator import simple_docx, simple_pdf

def build_report(title, fields, fmt="pdf"):
    sections = [(k, v) for k, v in fields.items()]
    return simple_pdf(title, sections) if fmt == "pdf" else simple_docx(title, sections)
