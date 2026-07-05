"""
api/schemas.py
---------------
Pydantic request/response models. This is what makes FastAPI's
auto-generated Swagger docs at /docs actually useful -- this file IS
the "Swagger UI API docs" deliverable from the brief.
"""

from typing import Optional
from pydantic import BaseModel, Field


class VitalsIn(BaseModel):
    heart_rate: Optional[float] = None
    systolic_bp: Optional[float] = None
    diastolic_bp: Optional[float] = None
    respiratory_rate: Optional[float] = None
    oxygen_saturation: Optional[float] = None
    temperature_c: Optional[float] = None
    pain_score: Optional[int] = None
    consciousness: Optional[str] = None


class IntakeIn(BaseModel):
    """Matches the frontend's `intake` object: { age, symptom_tags, vitals }."""
    age: Optional[int] = None
    symptom_tags: list[str] = []
    vitals: VitalsIn = VitalsIn()


class PatientDataIn(BaseModel):
    """Matches the frontend's `data` object: { name }."""
    name: str


class PatientCreate(BaseModel):
    """
    Matches the ACTUAL shape Michelle's form sends:
        { department, patient_id, intake: {...}, data: {...} }
    Note: patient_id from the frontend is IGNORED -- the backend always
    generates its own UUID as the canonical id, since that's what the
    heap/DB/websocket layer all key off of.
    """
    department: str
    patient_id: Optional[str] = None
    intake: IntakeIn
    data: PatientDataIn


class PatientCreateResponse(BaseModel):
    patient_id: str
    department: str
    urgency_level: str
    priority_score: float


class QueueItem(BaseModel):
    patient_id: str
    department: str
    priority: float
    urgency_level: Optional[str] = None
    waited_seconds: float
    name: Optional[str] = None


class RouteRequest(BaseModel):
    department: str = Field(..., description="Destination department")


class RouteResponse(BaseModel):
    patient_id: str
    department: str


class AnalyticsResponse(BaseModel):
    average_wait_seconds: float
    total_patients_served: int
    department_breakdown: dict[str, int]


class AdmitNextResponse(BaseModel):
    patient_id: str
    name: Optional[str] = None
    department: str
    urgency_level: Optional[str] = None
    priority_score: float