from copy import deepcopy
from datetime import datetime

from app.models.schemas import Alert, CommunicationLog, Guardian, Program, Student, User


class InMemoryStore:
    def __init__(self) -> None:
        self.students = [
            Student(
                id="s1",
                student_id="ST-001",
                name="Ananya S. Rao",
                grade=10,
                school="GHS Sarjapur",
                region="Bengaluru Urban",
                program_name="STEM Excellence Scholarship",
                attendance=92,
                average=88,
                academic_status="Strong",
                risk_level="Low",
                funds_received=12000,
                scholarship_approved=25000,
                guardian=Guardian(name="Srinivasa Rao", relation="Father", phone="+91 98450 12345"),
                pending_docs=["April Bus Receipt"],
                attendance_history=[
                    {"month": "Oct", "attendance": 90, "score": 85},
                    {"month": "Nov", "attendance": 94, "score": 87},
                    {"month": "Dec", "attendance": 88, "score": 82},
                    {"month": "Jan", "attendance": 95, "score": 90},
                    {"month": "Feb", "attendance": 92, "score": 88},
                    {"month": "Mar", "attendance": 93, "score": 89},
                ],
            ),
            Student(
                id="s2",
                student_id="ST-002",
                name="Rahul Kumar",
                grade=9,
                school="Adarsha Vidyalaya",
                region="Tumakuru",
                program_name="Rural Education Uplift",
                attendance=74,
                average=58,
                academic_status="Needs Attention",
                risk_level="High",
                funds_received=8000,
                scholarship_approved=20000,
                guardian=Guardian(name="Sunita Devi", relation="Mother", phone="+91 99000 67890"),
                pending_docs=["December Term Report"],
                attendance_history=[
                    {"month": "Oct", "attendance": 82, "score": 65},
                    {"month": "Nov", "attendance": 78, "score": 62},
                    {"month": "Dec", "attendance": 70, "score": 60},
                    {"month": "Jan", "attendance": 65, "score": 55},
                    {"month": "Feb", "attendance": 72, "score": 58},
                    {"month": "Mar", "attendance": 74, "score": 58},
                ],
            ),
            Student(
                id="s3",
                student_id="ST-003",
                name="Priyanka Patil",
                grade=11,
                school="PU College Hubballi",
                region="Hubballi",
                program_name="Girls Future Tech",
                attendance=88,
                average=75,
                academic_status="Stable",
                risk_level="Medium",
                funds_received=15000,
                scholarship_approved=35000,
                guardian=Guardian(name="Basavaraj Patil", relation="Father", phone="+91 97700 11223"),
                pending_docs=[],
                attendance_history=[
                    {"month": "Oct", "attendance": 85, "score": 72},
                    {"month": "Nov", "attendance": 88, "score": 75},
                    {"month": "Dec", "attendance": 84, "score": 70},
                    {"month": "Jan", "attendance": 90, "score": 78},
                    {"month": "Feb", "attendance": 88, "score": 75},
                    {"month": "Mar", "attendance": 88, "score": 75},
                ],
            ),
        ]

        self.users = [
            User(id="u1", name="Kavya Reddy", email="kavya.admin@ngo.org", role="ADMIN", status="Active"),
            User(id="u2", name="Sahana Patil", email="sahana.pm@ngo.org", role="PROJECT_MANAGER", status="Active"),
            User(id="u3", name="Gururaj Joshi", email="gururaj.teacher@school.edu", role="TEACHER", status="Active"),
            User(id="u4", name="Ananya S. Rao", email="ananya.rao@student.in", role="STUDENT", status="Active", student_id="ST-001"),
            User(id="u5", name="Rahul Kumar", email="rahul.kumar@student.in", role="STUDENT", status="Active", student_id="ST-002"),
        ]

        self.programs = [
            Program(
                id="p1",
                name="STEM Excellence Scholarship",
                objective="Supporting high-potential students in science and engineering.",
                budget=2500000,
                allocated=1850000,
                student_count=45,
                status="Active",
                region="Bengaluru Urban",
            ),
            Program(
                id="p2",
                name="Rural Education Uplift",
                objective="Bridging the urban-rural divide through consistent academic support.",
                budget=1200000,
                allocated=950000,
                student_count=32,
                status="Active",
                region="Tumakuru",
            ),
            Program(
                id="p3",
                name="Girls Future Tech",
                objective="Focused coding and robotics training for female students in Grade 8-12.",
                budget=1500000,
                allocated=1100000,
                student_count=20,
                status="Active",
                region="Hubballi",
            ),
        ]

        self.alerts = [
            Alert(
                id="al1",
                student_name="Rahul Kumar",
                type="Low Attendance",
                severity="Critical",
                message="Attendance dropped below 75% for 3 months.",
                owner="Sahana Patil",
                status="Open",
            ),
            Alert(
                id="al2",
                student_name="Priyanka Patil",
                type="Poor Grades",
                severity="Warning",
                message="Major dip in mathematics and chemistry performance trend.",
                owner="Gururaj Joshi",
                status="In Progress",
            ),
            Alert(
                id="al3",
                student_name="Ananya S. Rao",
                type="Missing Proofs",
                severity="Warning",
                message="Pending transport receipt required before final installment review.",
                owner="Kavya Reddy",
                status="Pending Approval",
            ),
        ]

        self.communication_log: list[CommunicationLog] = []

    def list_students(self) -> list[Student]:
        return deepcopy(self.students)

    def list_programs(self) -> list[Program]:
        return deepcopy(self.programs)

    def list_users(self) -> list[User]:
        return deepcopy(self.users)

    def list_alerts(self) -> list[Alert]:
        return deepcopy(self.alerts)

    def get_student(self, student_id: str) -> Student | None:
        return next((deepcopy(student) for student in self.students if student.id == student_id), None)

    def get_alert(self, alert_id: str) -> Alert | None:
        return next((deepcopy(alert) for alert in self.alerts if alert.id == alert_id), None)

    def update_alert_status(self, alert_id: str, status: str, note: str | None = None) -> Alert | None:
        for index, alert in enumerate(self.alerts):
            if alert.id == alert_id:
                updated = alert.model_copy(update={"status": status, "note": note or alert.note})
                self.alerts[index] = updated
                return deepcopy(updated)
        return None

    def append_communication(self, communication: CommunicationLog) -> CommunicationLog:
        self.communication_log.insert(0, communication)
        return deepcopy(communication)

    def list_communications(self) -> list[CommunicationLog]:
        return deepcopy(self.communication_log)


store = InMemoryStore()


def current_timestamp() -> str:
    return datetime.utcnow().isoformat(timespec="seconds") + "Z"
