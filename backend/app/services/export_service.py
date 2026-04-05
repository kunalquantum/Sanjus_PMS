from io import BytesIO

from openpyxl import Workbook
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.data.store import store
from app.services.report_service import build_impact_summary


def build_students_workbook() -> BytesIO:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Students"
    sheet.append(
        [
            "Student ID",
            "Name",
            "Grade",
            "School",
            "Program",
            "Attendance",
            "Average",
            "Funds Received",
            "Risk Level",
        ]
    )

    for student in store.list_students():
        sheet.append(
            [
                student.student_id,
                student.name,
                student.grade,
                student.school,
                student.program_name,
                student.attendance,
                student.average,
                student.funds_received,
                student.risk_level,
            ]
        )

    output = BytesIO()
    workbook.save(output)
    output.seek(0)
    return output


def build_impact_pdf() -> BytesIO:
    summary = build_impact_summary()
    output = BytesIO()
    pdf = canvas.Canvas(output, pagesize=A4)
    width, height = A4

    pdf.setTitle("NGO Impact Summary")
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(40, height - 50, "NGO Education Performance & Scholarship Management")
    pdf.setFont("Helvetica", 11)
    pdf.drawString(40, height - 70, "Mock-data-backed impact report preview")

    y = height - 110
    for key, value in summary.headline_metrics.items():
        pdf.drawString(40, y, f"{key.replace('_', ' ').title()}: {value}")
        y -= 18

    y -= 12
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(40, y, "Funder storyline")
    pdf.setFont("Helvetica", 11)
    y -= 20

    for line in summary.funder_storyline:
        pdf.drawString(50, y, f"- {line}")
        y -= 18

    pdf.showPage()
    pdf.save()
    output.seek(0)
    return output
