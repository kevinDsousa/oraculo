# Pydantic models (DTOs) for API responses
from pydantic import BaseModel, HttpUrl

class SherlockProfile(BaseModel):
    site_name: str
    profile_url: HttpUrl
    status: str

class Message(BaseModel):
    detail: str
