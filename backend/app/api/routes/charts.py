from fastapi import APIRouter, HTTPException

from app.services.chart_service import get_admin_overview_charts, get_student_monitoring_chart

router = APIRouter(tags=["charts"])


@router.get("/charts/admin-overview")
def admin_overview():
    return get_admin_overview_charts()


@router.get("/charts/student/{student_id}")
def student_charts(student_id: str):
    payload = get_student_monitoring_chart(student_id)
    if not payload:
        raise HTTPException(status_code=404, detail="Student not found")
    return payload
