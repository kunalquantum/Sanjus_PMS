from collections import Counter, defaultdict

from app.data.store import store
from app.models.schemas import AdminOverviewCharts, StudentMonitoringChartPayload


def get_admin_overview_charts() -> AdminOverviewCharts:
    students = store.list_students()
    programs = store.list_programs()
    total_budget = sum(program.budget for program in programs)
    total_allocated = sum(program.allocated for program in programs)

    month_labels = ["Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
    month_attendance_totals = defaultdict(list)
    month_growth = []

    for month in month_labels:
        present_scores = []
        for student in students:
            point = next((row for row in student.attendance_history if row.month == month), None)
            if point:
                present_scores.append(point.attendance)
        month_attendance_totals[month] = present_scores

    running_students = 0
    for index, month in enumerate(month_labels, start=1):
        running_students += max(1, len(students))
        month_growth.append({"month": month, "students": running_students})

    risk_counts = Counter(student.risk_level for student in students)

    return AdminOverviewCharts(
        fund_utilization_trend=[
            {
                "month": program.name.split()[0],
                "allocated": program.budget,
                "utilized": program.allocated,
            }
            for program in programs
        ],
        student_growth_trend=month_growth,
        program_distribution=[
            {
                "name": program.name,
                "value": program.student_count,
            }
            for program in programs
        ],
        headline_metrics={
            "total_students": len(students),
            "total_programs": len(programs),
            "total_budget": total_budget,
            "total_allocated": total_allocated,
            "utilization_percent": round((total_allocated / total_budget) * 100, 2) if total_budget else 0,
            "high_risk_students": risk_counts.get("High", 0),
        },
    )


def get_student_monitoring_chart(student_id: str) -> StudentMonitoringChartPayload | None:
    student = store.get_student(student_id)
    if not student:
        return None

    return StudentMonitoringChartPayload(
        student_id=student.id,
        student_name=student.name,
        attendance_trend=[
            {"month": point.month, "attendance": point.attendance}
            for point in student.attendance_history
        ],
        academic_trend=[
            {"month": point.month, "score": point.score}
            for point in student.attendance_history
        ],
        finance_summary={
            "funds_received": student.funds_received,
            "scholarship_approved": student.scholarship_approved,
            "utilization_percent": round(
                (student.funds_received / student.scholarship_approved) * 100, 2
            ) if student.scholarship_approved else 0,
            "pending_documents": student.pending_docs,
        },
    )
