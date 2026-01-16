from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True


class TableOne(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None


class ReadTableOne(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None
    class Config:
        from_attributes = True


class TableThree(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None


class ReadTableThree(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None
    class Config:
        from_attributes = True


class TableTwo(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None


class ReadTableTwo(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None
    class Config:
        from_attributes = True




class PutTableTwoId(BaseModel):
    id: Any = Field(...)
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



class PutTableOneId(BaseModel):
    id: Any = Field(...)
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



class PostTableTwo(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



class PostTableOne(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



class PutTableThreeId(BaseModel):
    id: Any = Field(...)
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



class PostTableThree(BaseModel):
    col1: Optional[str]=None
    col2: Optional[str]=None
    col3: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTableTwoIdQueryParams(BaseModel):
    """Query parameter validation for get_table_two_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTableOneIdQueryParams(BaseModel):
    """Query parameter validation for get_table_one_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableOneIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_one_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTableThreeIdQueryParams(BaseModel):
    """Query parameter validation for get_table_three_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableThreeIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_three_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableTwoIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_two_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
