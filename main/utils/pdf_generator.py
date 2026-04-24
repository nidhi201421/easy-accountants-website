import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from django.conf import settings


def generate_tax_pdf(obj):
    folder = os.path.join(settings.MEDIA_ROOT, "tax_pdfs")
    os.makedirs(folder, exist_ok=True)

    file_path = os.path.join(folder, f"taxform_{obj.id}.pdf")

    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    elements = []

    # TITLE
    elements.append(Paragraph("<b>Tax Form Details</b>", styles['Title']))
    elements.append(Spacer(1, 12))

    # PERSONAL INFO
    elements.append(Paragraph("<b>Personal Info</b>", styles['Heading2']))
    elements.append(Paragraph(f"Name: {obj.first_name} {obj.last_name}", styles['Normal']))
    elements.append(Paragraph(f"Email: {obj.email}", styles['Normal']))
    elements.append(Paragraph(f"Phone: {obj.phone}", styles['Normal']))
    elements.append(Paragraph(f"DOB: {obj.dob}", styles['Normal']))
    elements.append(Paragraph(f"TFN: {obj.tfn}", styles['Normal']))
    elements.append(Paragraph(f"Address: {obj.address}", styles['Normal']))
    elements.append(Paragraph(f"Residency: {obj.residency_status}", styles['Normal']))
    elements.append(Paragraph(f"Financial Year: {obj.financial_year}", styles['Normal']))
    elements.append(Spacer(1, 12))

    # INCOME
    elements.append(Paragraph("<b>Income Details</b>", styles['Heading2']))
    elements.append(Paragraph(f"Employer: {obj.employer_name}", styles['Normal']))
    elements.append(Paragraph(f"ABN: {obj.abn}", styles['Normal']))
    elements.append(Paragraph(f"Gross Income: {obj.gross_income}", styles['Normal']))
    elements.append(Paragraph(f"Tax Withheld: {obj.tax_withheld}", styles['Normal']))
    elements.append(Paragraph(f"Other Income: {obj.other_income}", styles['Normal']))
    elements.append(Spacer(1, 12))

    # DEDUCTIONS
    elements.append(Paragraph("<b>Deductions</b>", styles['Heading2']))
    elements.append(Paragraph(f"{obj.deductions}", styles['Normal']))
    elements.append(Spacer(1, 12))

    # BANK
    elements.append(Paragraph("<b>Bank Details</b>", styles['Heading2']))
    elements.append(Paragraph(f"Bank Name: {obj.bank_name}", styles['Normal']))
    elements.append(Paragraph(f"Account Name: {obj.account_name}", styles['Normal']))
    elements.append(Paragraph(f"BSB: {obj.bsb}", styles['Normal']))
    elements.append(Paragraph(f"Account Number: {obj.account_number}", styles['Normal']))
    elements.append(Spacer(1, 12))

    # NOTES
    elements.append(Paragraph("<b>Notes</b>", styles['Heading2']))
    elements.append(Paragraph(f"{obj.notes}", styles['Normal']))
    elements.append(Spacer(1, 12))

    # SIGNATURE
    if obj.signature:
        elements.append(Paragraph("<b>Signature</b>", styles['Heading2']))
        try:
            elements.append(Image(obj.signature.path, width=200, height=80))
        except:
            elements.append(Paragraph("Signature not available", styles['Normal']))

    doc.build(elements)

    return file_path