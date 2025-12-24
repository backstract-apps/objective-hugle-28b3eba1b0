from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class AdminUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class HealthDatabaseSources(BaseModel):
    source_name: Optional[str]=None
    base_url: Optional[str]=None
    data_type_synced: Optional[str]=None
    last_successful_sync_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadHealthDatabaseSources(BaseModel):
    source_name: Optional[str]=None
    base_url: Optional[str]=None
    data_type_synced: Optional[str]=None
    last_successful_sync_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class HealthContents(BaseModel):
    source_id: Optional[int]=None
    language_code: Optional[str]=None
    content_type: Optional[str]=None
    verified_response: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadHealthContents(BaseModel):
    source_id: Optional[int]=None
    language_code: Optional[str]=None
    content_type: Optional[str]=None
    verified_response: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Alerts(BaseModel):
    source_id: Optional[int]=None
    alert_level: Optional[str]=None
    geographical_scope: Optional[str]=None
    alert_message_text: Optional[str]=None
    start_time_dt: Optional[Any]=None


class ReadAlerts(BaseModel):
    source_id: Optional[int]=None
    alert_level: Optional[str]=None
    geographical_scope: Optional[str]=None
    alert_message_text: Optional[str]=None
    start_time_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserInteractions(BaseModel):
    user_identifier_hash: Optional[str]=None
    language_used: Optional[str]=None
    raw_query_text: Optional[str]=None
    detected_intent: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUserInteractions(BaseModel):
    user_identifier_hash: Optional[str]=None
    language_used: Optional[str]=None
    raw_query_text: Optional[str]=None
    detected_intent: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserInteractions(BaseModel):
    user_identifier_hash: Optional[str]=None
    language_used: Optional[str]=None
    raw_query_text: Optional[str]=None
    detected_intent: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserInteractionsId(BaseModel):
    id: int = Field(...)
    user_identifier_hash: Optional[str]=None
    language_used: Optional[str]=None
    raw_query_text: Optional[str]=None
    detected_intent: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHealthDatabaseSources(BaseModel):
    source_name: Optional[str]=None
    base_url: Optional[str]=None
    data_type_synced: Optional[str]=None
    last_successful_sync_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHealthDatabaseSourcesId(BaseModel):
    id: int = Field(...)
    source_name: Optional[str]=None
    base_url: Optional[str]=None
    data_type_synced: Optional[str]=None
    last_successful_sync_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHealthContents(BaseModel):
    source_id: Optional[int]=None
    language_code: Optional[str]=None
    content_type: Optional[str]=None
    verified_response: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHealthContentsId(BaseModel):
    id: int = Field(...)
    source_id: Optional[int]=None
    language_code: Optional[str]=None
    content_type: Optional[str]=None
    verified_response: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlerts(BaseModel):
    source_id: Optional[int]=None
    alert_level: Optional[str]=None
    geographical_scope: Optional[str]=None
    alert_message_text: Optional[str]=None
    start_time_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlertsId(BaseModel):
    id: int = Field(...)
    source_id: Optional[int]=None
    alert_level: Optional[str]=None
    geographical_scope: Optional[str]=None
    alert_message_text: Optional[str]=None
    start_time_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUserInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHealthDatabaseSourcesIdQueryParams(BaseModel):
    """Query parameter validation for get_health_database_sources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHealthContentsIdQueryParams(BaseModel):
    """Query parameter validation for get_health_contents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHealthContentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_health_contents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlertsIdQueryParams(BaseModel):
    """Query parameter validation for delete_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHealthDatabaseSourcesIdQueryParams(BaseModel):
    """Query parameter validation for delete_health_database_sources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlertsIdQueryParams(BaseModel):
    """Query parameter validation for get_alerts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserInteractionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_interactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
