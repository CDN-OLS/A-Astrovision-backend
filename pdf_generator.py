from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_pdf(data, filename="kundli.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, 800, "🕉 Kundli Report")

    c.setFont("Helvetica", 12)
    y = 760
    for key, value in data.items():
        c.drawString(50, y, f"{key}: {value}")
        y -= 20

    c.save()
    return filename
