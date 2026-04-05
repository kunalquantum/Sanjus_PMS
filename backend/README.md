# FastAPI Backend Blueprint

This backend is intentionally mock-data-backed for now.

Why this exists:
- Keep the React prototype presentable with local mock data
- Start real backend logic in Python
- Prepare chart aggregation, alert workflows, email generation, and export handling before database integration

Current state:
- No database yet
- No frontend API integration yet
- All backend logic runs on seeded in-memory data

## Run

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Key endpoints

- `GET /api/health`
- `GET /api/charts/admin-overview`
- `GET /api/charts/student/{student_id}`
- `GET /api/alerts`
- `POST /api/alerts/{alert_id}/status`
- `POST /api/alerts/{alert_id}/notify`
- `GET /api/communications`
- `GET /api/reports/impact-summary`
- `GET /api/exports/students.xlsx`
- `GET /api/exports/impact-report.pdf`

## Notes

- The frontend should continue using `src/data/mockData.js` until we are ready to switch to API-backed state.
- When database work starts, the repository layer in `app/data/store.py` can be replaced with SQLAlchemy or SQLModel without changing the service contracts much.
