from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Records(BaseModel):
    record_type: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadRecords(BaseModel):
    record_type: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRecords(BaseModel):
    record_type: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecordsId(BaseModel):
    id: Optional[int]=None
    record_type: Optional[str]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

