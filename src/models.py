"""Data models for Udemy course hierarchy."""
from pydantic import BaseModel
from typing import List, Optional

class Asset(BaseModel):
    id: int
    title: str
    asset_type: str
    url: Optional[str] = None
    drm: Optional[bool] = False

class Lecture(BaseModel):
    id: int
    title: str
    assets: List[Asset]

class Course(BaseModel):
    id: int
    title: str
    url: str
    lectures: List[Lecture] = []
