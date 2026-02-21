from pydantic import BaseModel
from typing import Optional

class StreamerCreate(BaseModel):
    name: str
    platform: str
    bio: Optional[str] = None
    profile_picture_url: Optional[str] = None
    video_url: Optional[str] = None
    channel_url: Optional[str] = None
    location: Optional[str] = None

class StreamerResponse(BaseModel):
    id: int
    name: str
    platform: str
    bio: Optional[str] = None
    profile_picture_url: Optional[str] = None
    video_url: Optional[str] = None
    channel_url: Optional[str] = None
    location: Optional[str] = None

    class Config:
        from_attributes = True