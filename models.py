from dataclasses import dataclass
from typing import Optional

@dataclass
class Volunteer:
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    skills: Optional[str] = None
    availability: Optional[str] = None
    emergency_contact: Optional[str] = None
    is_active: bool = True
    created_at: Optional[str] = None
    id: Optional[int] = None


@dataclass
class Opportunity:
    title: str
    description: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    required_skills: Optional[str] = None
    is_active: bool = True
    created_at: Optional[str] = None
    id: Optional[int] = None

@dataclass
class Shift:
    opportunity_id: int
    start_time: str
    end_time: str
    capacity: int
    id: Optional[int] = None

@dataclass
class Signup:
    volunteer_id: int
    shift_id: int
    status: str = "pending"
    created_at: Optional[str] = None
    id: Optional[int] = None

@dataclass
class HoursLog:
    signup_id: int
    hours: float
    attended: bool = False
    notes: Optional[str] = None
    logged_at: Optional[str] = None
    id: Optional[int] = None
