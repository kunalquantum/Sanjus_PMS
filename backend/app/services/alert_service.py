from app.data.store import current_timestamp, store
from app.models.schemas import AlertNotifyRequest, AlertStatusUpdate, CommunicationLog
from app.services.email_service import build_alert_email, resolve_recipient


def list_alerts():
    return store.list_alerts()


def update_alert_status(alert_id: str, payload: AlertStatusUpdate):
    return store.update_alert_status(alert_id, payload.status, payload.note)


def notify_alert(alert_id: str, payload: AlertNotifyRequest):
    alert = store.get_alert(alert_id)
    if not alert:
        return None

    draft = build_alert_email(alert, payload.recipient_type, payload.note)
    recipient_email, recipient_name = resolve_recipient(alert, payload.recipient_type)
    if payload.override_email:
        recipient_email = payload.override_email
        draft.to = payload.override_email

    communication = CommunicationLog(
        id=f"mail-{len(store.list_communications()) + 1}",
        alert_id=alert.id,
        student_name=alert.student_name,
        recipient_type=payload.recipient_type,
        recipient_name=recipient_name,
        recipient_email=recipient_email,
        subject=draft.subject,
        body=draft.body,
        sent_at=current_timestamp(),
    )
    store.append_communication(communication)

    return {
        "alert": alert,
        "email_draft": draft,
        "communication": communication,
    }
