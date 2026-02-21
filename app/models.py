from sqlalchemy import Column, Integer, String
from .database import Base

class Streamer(Base):
    __tablename__ = "streamers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    platform = Column(String, nullable=False)
    bio = Column(String)
    location = Column(String)
    channel_url =Column(String)
    profile_picture_url = Column(String)
    video_url = Column(String)