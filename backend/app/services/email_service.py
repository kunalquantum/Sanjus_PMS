from app.data.store import store
from app.models.schemas import Alert, EmailDraft, RecipientType


def resolve_recipient(alert: Alert, recipient_type: RecipientType) -> tuple[str, str]:
    admin_user = next((user for user in store.list_users() if user.role == "ADMIN"), None)
    owner_user = next((user for user in store.list_users() if user.name == alert.owner), None)
    student = next((student for student in store.list_students() if student.name == alert.student_name), None)
    student_user = next(
        (
            user
            for user in store.list_users()
            if user.student_id == (student.student_id if student else None) or user.name == alert.student_name
        ),
        None,
    )

    if recipient_type == "student":
        return (
            student_user.email if student_user else f"{alert.student_name.lower().replace(' ', '.')}@student.in",
            student.name if student else alert.student_name,
        )

    if recipient_type == "admin":
        return (
            admin_user.email if admin_user else "admin@ngo.org",
            admin_user.name if admin_user else "Admin Desk",
        )

    return (
        owner_user.email if owner_user else f"{alert.owner.lower().replace(' ', '.')}@ngo.org",
        owner_user.name if owner_user else alert.owner,
    )


def build_alert_email(alert: Alert, recipient_type: RecipientType, note: str | None = None) -> EmailDraft:
    student = next((student for student in store.list_students() if student.name == alert.student_name), None)
    to, recipient_name = resolve_recipient(alert, recipient_type)

    performance_summary = (
        f"Attendance: {student.attendance}% | Academic average: {student.average} | Funds received: INR {student.funds_received}"
        if student
        else "Performance snapshot will be available after backend and database sync."
    )

    if alert.type == "Low Attendance":
        next_action = "Please review attendance patterns and complete guardian outreach within 48 hours."
    elif alert.type == "Poor Grades":
        next_action = "Please schedule subject remediation support and update the academic intervention note."
    elif alert.type == "Missing Proofs":
        next_action = "Please collect the required proof documents before the next finance approval checkpoint."
    else:
        next_action = "Please review the alert and record the next operational action."

    return EmailDraft(
        to=to,
        recipient_name=recipient_name,
        subject=f"[{alert.severity}] {alert.type} - {alert.student_name}",
        body=(
            f"Dear {recipient_name},\n\n"
            "This is an automated alert notification from the NGO Education Performance & Scholarship Management System.\n\n"
            f"Student: {alert.student_name}\n"
            f"Alert Type: {alert.type}\n"
            f"Severity: {alert.severity}\n"
            f"Current Status: {alert.status}\n\n"
            f"Issue Summary:\n{alert.message}\n\n"
            f"Current Monitoring Snapshot:\n{performance_summary}\n\n"
            f"Recommended Next Action:\n{next_action}\n\n"
            f"Operational Note:\n{note or alert.note or 'No additional note provided.'}\n\n"
            "Please update the case workflow after taking action.\n\n"
            "Regards,\nNGO Operations Desk"
        ),
    )
