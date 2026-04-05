from typing import Literal

from pydantic import BaseModel, Field


Severity = Literal["Info", "Warning", "Critical"]
AlertStatus = Literal["Open", "In Progress", "Resolved", "Flagged", "Pending Approval"]
RecipientType = Literal["owner", "student", "admin"]


class Guardian(BaseModel):
    name: str
    relation: str
    phone: str


class AttendancePoint(BaseModel):
    month: str
    attendance: int
    score: int


class Student(BaseModel):
    id: str
    student_id: str
    name: str
    grade: int
    school: str
    region: str
    program_name: str
    attendance: int
    average: int
    academic_status: str
    risk_level: str
    funds_received: int
    scholarship_approved: int
    guardian: Guardian
    pending_docs: list[str] = Field(default_factory=list)
    attendance_history: list[AttendancePoint] = Field(default_factory=list)


class User(BaseModel):
    id: str
    name: str
    email: str
    role: str
    status: str
    student_id: str | None = None


class Program(BaseModel):
    id: str
    name: str
    objective: str
    budget: int
    allocated: int
    student_count: int
    status: str
    region: str


class Alert(BaseModel):
    id: str
    student_name: str
    type: str
    severity: Severity
    message: str
    owner: str
    status: AlertStatus
    note: str | None = None


class CommunicationLog(BaseModel):
    id: str
    alert_id: str
    student_name: str
    recipient_type: RecipientType
    recipient_name: str
    recipient_email: str
    subject: str
    body: str
    status: str = "Sent"
    sent_at: str


class AlertStatusUpdate(BaseModel):
    status: AlertStatus
    note: str | None = None


class AlertNotifyRequest(BaseModel):
    recipient_type: RecipientType = "owner"
    note: str | None = None
    override_email: str | None = None


class EmailDraft(BaseModel):
    to: str
    recipient_name: str
    subject: str
    body: str


class ChartSeriesPoint(BaseModel):
    label: str
    value: float


class AdminOverviewCharts(BaseModel):
    fund_utilization_trend: list[dict]
    student_growth_trend: list[dict]
    program_distribution: list[dict]
    headline_metrics: dict


class StudentMonitoringChartPayload(BaseModel):
    student_id: str
    student_name: str
    attendance_trend: list[dict]
    academic_trend: list[dict]
    finance_summary: dict


class ImpactSummary(BaseModel):
    headline_metrics: dict
    risk_breakdown: list[dict]
    regional_distribution: list[dict]
    funder_storyline: list[str]
