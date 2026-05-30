
from io import BytesIO
from datetime import date
import textwrap

def dataframe_to_csv_bytes(df):
    return df.to_csv(index=False).encode("utf-8")

def simple_docx(title, sections):
    try:
        from docx import Document
        from docx.shared import Inches
        doc = Document()
        doc.add_heading(title, 0)
        doc.add_paragraph(f"Generated on {date.today().isoformat()}")
        for heading, body in sections:
            doc.add_heading(heading, level=1)
            if isinstance(body, list):
                for item in body:
                    doc.add_paragraph(str(item), style="List Bullet")
            else:
                doc.add_paragraph(str(body))
        bio = BytesIO(); doc.save(bio); bio.seek(0); return bio.getvalue()
    except Exception as e:
        return (title + "\n\n" + "\n\n".join([h+"\n"+str(b) for h,b in sections])).encode("utf-8")

def simple_pdf(title, sections):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfgen import canvas
        from reportlab.lib.units import inch
        bio = BytesIO(); c = canvas.Canvas(bio, pagesize=A4)
        width, height = A4
        x, y = inch*0.75, height - inch*0.75
        def clean(s):
            return str(s).replace("–","-").replace("—","-").replace("•","-").replace("₹","Rs.")
        c.setFont("Helvetica-Bold", 15); c.drawString(x, y, clean(title)); y -= 28
        c.setFont("Helvetica", 9); c.drawString(x, y, f"Generated on {date.today().isoformat()}"); y -= 26
        for heading, body in sections:
            if y < inch:
                c.showPage(); y = height - inch
            c.setFont("Helvetica-Bold", 12); c.drawString(x, y, clean(heading)); y -= 18
            c.setFont("Helvetica", 9)
            lines = []
            if isinstance(body, list):
                for item in body: lines.extend(textwrap.wrap("- " + clean(item), 92))
            else:
                lines = textwrap.wrap(clean(body), 92)
            for line in lines:
                if y < inch:
                    c.showPage(); y = height - inch; c.setFont("Helvetica", 9)
                c.drawString(x, y, line); y -= 13
            y -= 8
        c.save(); bio.seek(0); return bio.getvalue()
    except Exception:
        return simple_docx(title, sections)
