from collections import Counter

from app.data.store import store
from app.models.schemas import ImpactSummary


def build_impact_summary() -> ImpactSummary:
    students = store.list_students()
    programs = store.list_programs()
    alerts = store.list_alerts()

    region_counts = Counter(student.region for student in students)
    risk_counts = Counter(student.risk_level for student in students)

    total_funds = sum(student.funds_received for student in students)
    avg_attendance = round(sum(student.attendance for student in students) / len(students), 2) if students else 0
    avg_score = round(sum(student.average for student in students) / len(students), 2) if students else 0

    return ImpactSummary(
        headline_metrics={
            "students_supported": len(students),
            "active_programs": len(programs),
            "open_alerts": len([alert for alert in alerts if alert.status != "Resolved"]),
            "average_attendance": avg_attendance,
            "average_score": avg_score,
            "funds_disbursed": total_funds,
        },
        risk_breakdown=[
            {"label": level, "value": count}
            for level, count in risk_counts.items()
        ],
        regional_distribution=[
            {"label": region, "value": count}
            for region, count in region_counts.items()
        ],
        funder_storyline=[
            "Funding improved retention in high-risk cohorts with focused attendance follow-up.",
            "Academic support is stabilizing average scores across active scholarship programs.",
            "Document and proof tracking remains a live governance workflow for final disbursements.",
        ],
    )
