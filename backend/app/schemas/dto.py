from typing import Any
from pydantic import BaseModel, EmailStr
class LoginRequest(BaseModel): email: EmailStr; password: str
class TokenResponse(BaseModel): access_token: str; token_type: str = 'bearer'
class PositionCreate(BaseModel): title: str; status: str = 'OPEN'; description: str = ''
class CandidateUpdate(BaseModel):
    full_name: str|None=None; email: str|None=None; phone: str|None=None; review_status: str|None=None; expected_salary: str|None=None; extraction_json: dict[str, Any]|None=None
class NoteCreate(BaseModel): note: str
