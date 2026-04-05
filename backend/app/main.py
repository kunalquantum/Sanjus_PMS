from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.alerts import router as alerts_router
from app.api.routes.charts import router as charts_router
from app.api.routes.exports import router as exports_router
from app.api.routes.health import router as health_router
from app.api.routes.reports import router as reports_router


app = FastAPI(
    title="NGO Education Performance & Scholarship Management API",
    version="0.1.0",
    description="Mock-data-backed backend for chart logic, alert workflows, and export generation.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")
app.include_router(charts_router, prefix="/api")
app.include_router(alerts_router, prefix="/api")
app.include_router(reports_router, prefix="/api")
app.include_router(exports_router, prefix="/api")


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "NGO Education Performance & Scholarship Management API is running.",
    }
