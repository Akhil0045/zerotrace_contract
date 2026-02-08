from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import pdfplumber
import os
from datetime import datetime

def generate_certificate(output_path, device_serial, device_model, destruction_method, institute_logo_path):
    # Create a PDF document
    doc = SimpleDocTemplate(output_path, pagesize=letter)

    # Create a list to hold the elements of the PDF
    elements = []

    # Add institute logo
    if institute_logo_path and os.path.exists(institute_logo_path):
        logo = Image(institute_logo_path, width=150, height=150)
        elements.append(logo)
        elements.append(Spacer(1, 12))
    else:
        print(f"Warning: Logo not found at {institute_logo_path}")

    # Add title
    title_style = ParagraphStyle(
        "TitleStyle",
        parent=getSampleStyleSheet()["Title"],
        fontName="Helvetica-Bold",
        fontSize=25,
        spaceAfter=20,
    )
    title1 = Paragraph("Certificate of Data Destruction", title_style)
    elements.extend([title1, Spacer(1, 20)])

    # Add body text
    body_style = ParagraphStyle(
        "BodyStyle",
        parent=getSampleStyleSheet()["BodyText"],
        fontSize=14,
        spaceAfter=6,
        leading=18,
        alignment=1
    )

    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cert_text = f"This is to certify that the storage device described below has been<br/>\
                 permanently purged/sanitized in accordance with:<br/>\
                 <font color='blue' size='16'><b>{destruction_method}</b></font><br/><br/>\
                 Device Model: <b>{device_model}</b><br/>\
                 Device Serial: <b>{device_serial}</b><br/><br/>\
                 Date of Destruction: {current_date}<br/><br/>\
                 Status: <font color='red'><b>PERMANENTLY DESTROYED</b></font>"

    paragraph = Paragraph(cert_text, body_style)
    elements.extend([paragraph, Spacer(1, 12)])

    # Build the PDF document
    doc.build(elements)

    print(f"Certificate generated and saved at: {output_path}")


def extract_certificate(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        # Extract text from each page
        text = ""
        for page in pdf.pages:
            text += page.extract_text()
        lines = text.splitlines()

        # Simple extraction based on expected format order in the PDF text
        # Note: PDF extraction can be brittle. We assume the text comes out in order.
        # "Destruction Method" might appear after "in accordance with:"
        # "Device Model:" ...
        # "Device Serial:" ...
        
        destruction_method = ""
        device_model = ""
        device_serial = ""

        # Basic parsing loop
        for i, line in enumerate(lines):
            if "in accordance with:" in line:
                # The next line might contain the method if it's on a new line
                if i + 1 < len(lines):
                    destruction_method = lines[i+1].strip()
            elif "Device Model:" in line:
                device_model = line.split("Device Model:")[-1].strip()
            elif "Device Serial:" in line:
                device_serial = line.split("Device Serial:")[-1].strip()

        return (device_serial, device_model, destruction_method)
    