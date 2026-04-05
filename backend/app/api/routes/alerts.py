from fastapi import APIRouter, HTTPException

from app.data.store import store
from app.models.schemas import AlertNotifyRequest, AlertStatusUpdate
from app.services.alert_service import list_alerts, notify_alert, update_alert_status

router = APIRouter(tags=["alerts"])


@router.get("/alerts")
def get_alerts():
    return {
        "items": list_alerts(),
        "communication_log": store.list_communications(),
    }


@router.post("/alerts/{alert_id}/status")
def patch_alert_status(alert_id: str, payload: AlertStatusUpdate):
    updated = update_alert_status(alert_id, payload)
    if not updated:
        raise HTTPException(status_code=404, detail="Alert not found")
    return updated


@router.post("/alerts/{alert_id}/notify")
def send_alert_notification(alert_id: str, payload: AlertNotifyRequest):
    result = notify_alert(alert_id, payload)
    if not result:
        raise HTTPException(status_code=404, detail="Alert not found")
    return result


@router.get("/communications")
def get_communications():
    return {"items": store.list_communications()}
