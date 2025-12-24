from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_alerts(db: Session):

    query = db.query(models.Alerts)

    alerts_all = query.all()
    alerts_all = (
        [new_data.to_dict() for new_data in alerts_all] if alerts_all else alerts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_all": alerts_all},
    }
    return res


async def get_health_database_sources(db: Session):

    query = db.query(models.HealthDatabaseSources)

    health_database_sources_all = query.all()
    health_database_sources_all = (
        [new_data.to_dict() for new_data in health_database_sources_all]
        if health_database_sources_all
        else health_database_sources_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_database_sources_all": health_database_sources_all},
    }
    return res


async def get_user_interactions_id(db: Session, id: int):

    query = db.query(models.UserInteractions)
    query = query.filter(and_(models.UserInteractions.id == id))

    user_interactions_one = query.first()

    user_interactions_one = (
        (
            user_interactions_one.to_dict()
            if hasattr(user_interactions_one, "to_dict")
            else vars(user_interactions_one)
        )
        if user_interactions_one
        else user_interactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interactions_one": user_interactions_one},
    }
    return res


async def post_user_interactions(db: Session, raw_data: schemas.PostUserInteractions):
    user_identifier_hash: str = raw_data.user_identifier_hash
    language_used: str = raw_data.language_used
    raw_query_text: str = raw_data.raw_query_text
    detected_intent: str = raw_data.detected_intent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "created_at_dt": created_at_dt,
        "language_used": language_used,
        "raw_query_text": raw_query_text,
        "detected_intent": detected_intent,
        "user_identifier_hash": user_identifier_hash,
    }
    new_user_interactions = models.UserInteractions(**record_to_be_added)
    db.add(new_user_interactions)
    db.commit()
    # db.refresh(new_user_interactions)
    user_interactions_inserted_record = new_user_interactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_interactions_inserted_record": user_interactions_inserted_record
        },
    }
    return res


async def put_user_interactions_id(
    db: Session, raw_data: schemas.PutUserInteractionsId
):
    id: int = raw_data.id
    user_identifier_hash: str = raw_data.user_identifier_hash
    language_used: str = raw_data.language_used
    raw_query_text: str = raw_data.raw_query_text
    detected_intent: str = raw_data.detected_intent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserInteractions)
    query = query.filter(and_(models.UserInteractions.id == id))
    user_interactions_edited_record = query.first()

    if user_interactions_edited_record:
        for key, value in {
            "id": id,
            "created_at_dt": created_at_dt,
            "language_used": language_used,
            "raw_query_text": raw_query_text,
            "detected_intent": detected_intent,
            "user_identifier_hash": user_identifier_hash,
        }.items():
            setattr(user_interactions_edited_record, key, value)

        db.commit()

        # db.refresh(user_interactions_edited_record)

        user_interactions_edited_record = (
            user_interactions_edited_record.to_dict()
            if hasattr(user_interactions_edited_record, "to_dict")
            else vars(user_interactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interactions_edited_record": user_interactions_edited_record},
    }
    return res


async def get_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    admin_users_one = query.first()

    admin_users_one = (
        (
            admin_users_one.to_dict()
            if hasattr(admin_users_one, "to_dict")
            else vars(admin_users_one)
        )
        if admin_users_one
        else admin_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_one": admin_users_one},
    }
    return res


async def post_admin_users(db: Session, raw_data: schemas.PostAdminUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_admin_users = models.AdminUsers(**record_to_be_added)
    db.add(new_admin_users)
    db.commit()
    # db.refresh(new_admin_users)
    admin_users_inserted_record = new_admin_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_inserted_record": admin_users_inserted_record},
    }
    return res


async def put_admin_users_id(db: Session, raw_data: schemas.PutAdminUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))
    admin_users_edited_record = query.first()

    if admin_users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(admin_users_edited_record, key, value)

        db.commit()

        # db.refresh(admin_users_edited_record)

        admin_users_edited_record = (
            admin_users_edited_record.to_dict()
            if hasattr(admin_users_edited_record, "to_dict")
            else vars(admin_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_edited_record": admin_users_edited_record},
    }
    return res


async def get_health_database_sources_id(db: Session, id: int):

    query = db.query(models.HealthDatabaseSources)
    query = query.filter(and_(models.HealthDatabaseSources.id == id))

    health_database_sources_one = query.first()

    health_database_sources_one = (
        (
            health_database_sources_one.to_dict()
            if hasattr(health_database_sources_one, "to_dict")
            else vars(health_database_sources_one)
        )
        if health_database_sources_one
        else health_database_sources_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_database_sources_one": health_database_sources_one},
    }
    return res


async def post_health_database_sources(
    db: Session, raw_data: schemas.PostHealthDatabaseSources
):
    source_name: str = raw_data.source_name
    base_url: str = raw_data.base_url
    data_type_synced: str = raw_data.data_type_synced
    last_successful_sync_dt: str = convert_to_datetime(raw_data.last_successful_sync_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "base_url": base_url,
        "source_name": source_name,
        "created_at_dt": created_at_dt,
        "data_type_synced": data_type_synced,
        "last_successful_sync_dt": last_successful_sync_dt,
    }
    new_health_database_sources = models.HealthDatabaseSources(**record_to_be_added)
    db.add(new_health_database_sources)
    db.commit()
    # db.refresh(new_health_database_sources)
    health_database_sources_inserted_record = new_health_database_sources.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "health_database_sources_inserted_record": health_database_sources_inserted_record
        },
    }
    return res


async def put_health_database_sources_id(
    db: Session, raw_data: schemas.PutHealthDatabaseSourcesId
):
    id: int = raw_data.id
    source_name: str = raw_data.source_name
    base_url: str = raw_data.base_url
    data_type_synced: str = raw_data.data_type_synced
    last_successful_sync_dt: str = convert_to_datetime(raw_data.last_successful_sync_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.HealthDatabaseSources)
    query = query.filter(and_(models.HealthDatabaseSources.id == id))
    health_database_sources_edited_record = query.first()

    if health_database_sources_edited_record:
        for key, value in {
            "id": id,
            "base_url": base_url,
            "source_name": source_name,
            "created_at_dt": created_at_dt,
            "data_type_synced": data_type_synced,
            "last_successful_sync_dt": last_successful_sync_dt,
        }.items():
            setattr(health_database_sources_edited_record, key, value)

        db.commit()

        # db.refresh(health_database_sources_edited_record)

        health_database_sources_edited_record = (
            health_database_sources_edited_record.to_dict()
            if hasattr(health_database_sources_edited_record, "to_dict")
            else vars(health_database_sources_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "health_database_sources_edited_record": health_database_sources_edited_record
        },
    }
    return res


async def get_health_contents_id(db: Session, id: int):

    query = db.query(models.HealthContents)
    query = query.filter(and_(models.HealthContents.id == id))

    health_contents_one = query.first()

    health_contents_one = (
        (
            health_contents_one.to_dict()
            if hasattr(health_contents_one, "to_dict")
            else vars(health_contents_one)
        )
        if health_contents_one
        else health_contents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_contents_one": health_contents_one},
    }
    return res


async def post_health_contents(db: Session, raw_data: schemas.PostHealthContents):
    source_id: int = raw_data.source_id
    language_code: str = raw_data.language_code
    content_type: str = raw_data.content_type
    verified_response: str = raw_data.verified_response
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "source_id": source_id,
        "content_type": content_type,
        "created_at_dt": created_at_dt,
        "language_code": language_code,
        "verified_response": verified_response,
    }
    new_health_contents = models.HealthContents(**record_to_be_added)
    db.add(new_health_contents)
    db.commit()
    # db.refresh(new_health_contents)
    health_contents_inserted_record = new_health_contents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_contents_inserted_record": health_contents_inserted_record},
    }
    return res


async def put_health_contents_id(db: Session, raw_data: schemas.PutHealthContentsId):
    id: int = raw_data.id
    source_id: int = raw_data.source_id
    language_code: str = raw_data.language_code
    content_type: str = raw_data.content_type
    verified_response: str = raw_data.verified_response
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.HealthContents)
    query = query.filter(and_(models.HealthContents.id == id))
    health_contents_edited_record = query.first()

    if health_contents_edited_record:
        for key, value in {
            "id": id,
            "source_id": source_id,
            "content_type": content_type,
            "created_at_dt": created_at_dt,
            "language_code": language_code,
            "verified_response": verified_response,
        }.items():
            setattr(health_contents_edited_record, key, value)

        db.commit()

        # db.refresh(health_contents_edited_record)

        health_contents_edited_record = (
            health_contents_edited_record.to_dict()
            if hasattr(health_contents_edited_record, "to_dict")
            else vars(health_contents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_contents_edited_record": health_contents_edited_record},
    }
    return res


async def delete_health_contents_id(db: Session, id: int):

    query = db.query(models.HealthContents)
    query = query.filter(and_(models.HealthContents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        health_contents_deleted = record_to_delete.to_dict()
    else:
        health_contents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_contents_deleted": health_contents_deleted},
    }
    return res


async def post_alerts(db: Session, raw_data: schemas.PostAlerts):
    source_id: int = raw_data.source_id
    alert_level: str = raw_data.alert_level
    geographical_scope: str = raw_data.geographical_scope
    alert_message_text: str = raw_data.alert_message_text
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)

    record_to_be_added = {
        "source_id": source_id,
        "alert_level": alert_level,
        "start_time_dt": start_time_dt,
        "alert_message_text": alert_message_text,
        "geographical_scope": geographical_scope,
    }
    new_alerts = models.Alerts(**record_to_be_added)
    db.add(new_alerts)
    db.commit()
    # db.refresh(new_alerts)
    alerts_inserted_record = new_alerts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_inserted_record": alerts_inserted_record},
    }
    return res


async def put_alerts_id(db: Session, raw_data: schemas.PutAlertsId):
    id: int = raw_data.id
    source_id: int = raw_data.source_id
    alert_level: str = raw_data.alert_level
    geographical_scope: str = raw_data.geographical_scope
    alert_message_text: str = raw_data.alert_message_text
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))
    alerts_edited_record = query.first()

    if alerts_edited_record:
        for key, value in {
            "id": id,
            "source_id": source_id,
            "alert_level": alert_level,
            "start_time_dt": start_time_dt,
            "alert_message_text": alert_message_text,
            "geographical_scope": geographical_scope,
        }.items():
            setattr(alerts_edited_record, key, value)

        db.commit()

        # db.refresh(alerts_edited_record)

        alerts_edited_record = (
            alerts_edited_record.to_dict()
            if hasattr(alerts_edited_record, "to_dict")
            else vars(alerts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_edited_record": alerts_edited_record},
    }
    return res


async def delete_alerts_id(db: Session, id: int):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alerts_deleted = record_to_delete.to_dict()
    else:
        alerts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_deleted": alerts_deleted},
    }
    return res


async def delete_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_users_deleted = record_to_delete.to_dict()
    else:
        admin_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_deleted": admin_users_deleted},
    }
    return res


async def get_health_contents(db: Session):

    query = db.query(models.HealthContents)

    health_contents_all = query.all()
    health_contents_all = (
        [new_data.to_dict() for new_data in health_contents_all]
        if health_contents_all
        else health_contents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_contents_all": health_contents_all},
    }
    return res


async def delete_health_database_sources_id(db: Session, id: int):

    query = db.query(models.HealthDatabaseSources)
    query = query.filter(and_(models.HealthDatabaseSources.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        health_database_sources_deleted = record_to_delete.to_dict()
    else:
        health_database_sources_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"health_database_sources_deleted": health_database_sources_deleted},
    }
    return res


async def get_admin_users(db: Session):

    query = db.query(models.AdminUsers)

    admin_users_all = query.all()
    admin_users_all = (
        [new_data.to_dict() for new_data in admin_users_all]
        if admin_users_all
        else admin_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_all": admin_users_all},
    }
    return res


async def get_alerts_id(db: Session, id: int):

    query = db.query(models.Alerts)
    query = query.filter(and_(models.Alerts.id == id))

    alerts_one = query.first()

    alerts_one = (
        (alerts_one.to_dict() if hasattr(alerts_one, "to_dict") else vars(alerts_one))
        if alerts_one
        else alerts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alerts_one": alerts_one},
    }
    return res


async def delete_user_interactions_id(db: Session, id: int):

    query = db.query(models.UserInteractions)
    query = query.filter(and_(models.UserInteractions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_interactions_deleted = record_to_delete.to_dict()
    else:
        user_interactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interactions_deleted": user_interactions_deleted},
    }
    return res


async def get_user_interactions(db: Session):

    query = db.query(models.UserInteractions)

    user_interactions_all = query.all()
    user_interactions_all = (
        [new_data.to_dict() for new_data in user_interactions_all]
        if user_interactions_all
        else user_interactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_interactions_all": user_interactions_all},
    }
    return res
