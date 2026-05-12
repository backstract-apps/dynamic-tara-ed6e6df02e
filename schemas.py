from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class PomodoroSessions(BaseModel):
    task_id: Optional[Union[int, float]]=None
    user_id: int
    session_type: str
    duration_minutes: int
    was_completed: int
    started_at_dt: Any
    completed_at_dt: Optional[Any]=None


class ReadPomodoroSessions(BaseModel):
    task_id: Optional[Union[int, float]]=None
    user_id: int
    session_type: str
    duration_minutes: int
    was_completed: int
    started_at_dt: Any
    completed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    estimated_pomodoros: int
    completed_pomodoros: int
    due_date: Optional[str]=None
    sort_order: int
    tags: Optional[str]=None
    created_at_dt: Any
    updated_at_dt: Any


class ReadTasks(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    status: str
    priority: str
    estimated_pomodoros: int
    completed_pomodoros: int
    due_date: Optional[str]=None
    sort_order: int
    tags: Optional[str]=None
    created_at_dt: Any
    updated_at_dt: Any
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: int
    work_duration: int
    short_break_duration: int
    long_break_duration: int
    long_break_interval: int
    auto_start_breaks: int
    auto_start_pomodoros: int
    notification_sound: str
    updated_at_dt: Any


class ReadUserSettings(BaseModel):
    user_id: int
    work_duration: int
    short_break_duration: int
    long_break_duration: int
    long_break_interval: int
    auto_start_breaks: int
    auto_start_pomodoros: int
    notification_sound: str
    updated_at_dt: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    work_duration: Union[int, float] = Field(...)
    short_break_duration: Union[int, float] = Field(...)
    long_break_duration: Union[int, float] = Field(...)
    long_break_interval: Union[int, float] = Field(...)
    auto_start_breaks: Union[int, float] = Field(...)
    auto_start_pomodoros: Union[int, float] = Field(...)
    notification_sound: str = Field(..., max_length=20)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=10)
    estimated_pomodoros: Union[int, float] = Field(...)
    completed_pomodoros: Union[int, float] = Field(...)
    due_date: Optional[str]=None
    sort_order: Union[int, float] = Field(...)
    tags: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    status: str = Field(..., max_length=20)
    priority: str = Field(..., max_length=10)
    estimated_pomodoros: Union[int, float] = Field(...)
    completed_pomodoros: Union[int, float] = Field(...)
    due_date: Optional[str]=None
    sort_order: Union[int, float] = Field(...)
    tags: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    work_duration: Union[int, float] = Field(...)
    short_break_duration: Union[int, float] = Field(...)
    long_break_duration: Union[int, float] = Field(...)
    long_break_interval: Union[int, float] = Field(...)
    auto_start_breaks: Union[int, float] = Field(...)
    auto_start_pomodoros: Union[int, float] = Field(...)
    notification_sound: str = Field(..., max_length=20)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPomodoroSessions(BaseModel):
    task_id: Optional[Union[int, float]]=None
    user_id: Union[int, float] = Field(...)
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    was_completed: Union[int, float] = Field(...)
    started_at_dt: str = Field(..., max_length=100)
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPomodoroSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    task_id: Optional[Union[int, float]]=None
    user_id: Union[int, float] = Field(...)
    session_type: str = Field(..., max_length=20)
    duration_minutes: Union[int, float] = Field(...)
    was_completed: Union[int, float] = Field(...)
    started_at_dt: str = Field(..., max_length=100)
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPomodoroSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_pomodoro_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePomodoroSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pomodoro_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
