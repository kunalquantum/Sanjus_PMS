from fastapi import APIRouter

from app.services.report_service import build_impact_summary

router = APIRouter(tags=["reports"])


@router.get("/reports/impact-summary")
def impact_summary():
    return build_impact_summary()
