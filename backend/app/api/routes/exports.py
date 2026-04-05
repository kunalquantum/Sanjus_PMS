from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.services.export_service import build_impact_pdf, build_students_workbook

router = APIRouter(tags=["exports"])


@router.get("/exports/students.xlsx")
def export_students_excel():
    workbook = build_students_workbook()
    return StreamingResponse(
        workbook,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="students.xlsx"'},
    )


@router.get("/exports/impact-report.pdf")
def export_impact_pdf():
    pdf = build_impact_pdf()
    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="impact-report.pdf"'},
    )
