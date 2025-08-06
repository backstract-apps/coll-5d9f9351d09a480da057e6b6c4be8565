from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_parking_areas(db: Session):

    query = db.query(models.ParkingAreas)

    parking_areas_all = query.all()
    parking_areas_all = (
        [new_data.to_dict() for new_data in parking_areas_all]
        if parking_areas_all
        else parking_areas_all
    )
    res = {
        "parking_areas_all": parking_areas_all,
    }
    return res


async def get_parking_areas_id(db: Session, id: int):

    query = db.query(models.ParkingAreas)
    query = query.filter(and_(models.ParkingAreas.id == id))

    parking_areas_one = query.first()

    parking_areas_one = (
        (
            parking_areas_one.to_dict()
            if hasattr(parking_areas_one, "to_dict")
            else vars(parking_areas_one)
        )
        if parking_areas_one
        else parking_areas_one
    )

    res = {
        "parking_areas_one": parking_areas_one,
    }
    return res


async def post_parking_areas(db: Session, raw_data: schemas.PostParkingAreas):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_parking_areas = models.ParkingAreas(**record_to_be_added)
    db.add(new_parking_areas)
    db.commit()
    db.refresh(new_parking_areas)
    parking_areas_inserted_record = new_parking_areas.to_dict()

    res = {
        "parking_areas_inserted_record": parking_areas_inserted_record,
    }
    return res


async def put_parking_areas_id(db: Session, raw_data: schemas.PutParkingAreasId):
    id: int = raw_data.id
    name: str = raw_data.name

    query = db.query(models.ParkingAreas)
    query = query.filter(and_(models.ParkingAreas.id == id))
    parking_areas_edited_record = query.first()

    if parking_areas_edited_record:
        for key, value in {"id": id, "name": name}.items():
            setattr(parking_areas_edited_record, key, value)

        db.commit()
        db.refresh(parking_areas_edited_record)

        parking_areas_edited_record = (
            parking_areas_edited_record.to_dict()
            if hasattr(parking_areas_edited_record, "to_dict")
            else vars(parking_areas_edited_record)
        )
    res = {
        "parking_areas_edited_record": parking_areas_edited_record,
    }
    return res


async def delete_parking_areas_id(db: Session, id: int):

    query = db.query(models.ParkingAreas)
    query = query.filter(and_(models.ParkingAreas.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_areas_deleted = record_to_delete.to_dict()
    else:
        parking_areas_deleted = record_to_delete
    res = {
        "parking_areas_deleted": parking_areas_deleted,
    }
    return res


async def get_parking_spaces(db: Session):

    query = db.query(models.ParkingSpaces)

    parking_spaces_all = query.all()
    parking_spaces_all = (
        [new_data.to_dict() for new_data in parking_spaces_all]
        if parking_spaces_all
        else parking_spaces_all
    )
    res = {
        "parking_spaces_all": parking_spaces_all,
    }
    return res


async def get_parking_spaces_id(db: Session, id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))

    parking_spaces_one = query.first()

    parking_spaces_one = (
        (
            parking_spaces_one.to_dict()
            if hasattr(parking_spaces_one, "to_dict")
            else vars(parking_spaces_one)
        )
        if parking_spaces_one
        else parking_spaces_one
    )

    res = {
        "parking_spaces_one": parking_spaces_one,
    }
    return res


async def post_parking_spaces(db: Session, raw_data: schemas.PostParkingSpaces):
    parking_area_id: int = raw_data.parking_area_id
    space_number: str = raw_data.space_number
    is_occupied: int = raw_data.is_occupied

    record_to_be_added = {
        "is_occupied": is_occupied,
        "space_number": space_number,
        "parking_area_id": parking_area_id,
    }
    new_parking_spaces = models.ParkingSpaces(**record_to_be_added)
    db.add(new_parking_spaces)
    db.commit()
    db.refresh(new_parking_spaces)
    parking_spaces_inserted_record = new_parking_spaces.to_dict()

    res = {
        "parking_spaces_inserted_record": parking_spaces_inserted_record,
    }
    return res


async def put_parking_spaces_id(db: Session, raw_data: schemas.PutParkingSpacesId):
    id: int = raw_data.id
    parking_area_id: int = raw_data.parking_area_id
    space_number: str = raw_data.space_number
    is_occupied: int = raw_data.is_occupied

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))
    parking_spaces_edited_record = query.first()

    if parking_spaces_edited_record:
        for key, value in {
            "id": id,
            "is_occupied": is_occupied,
            "space_number": space_number,
            "parking_area_id": parking_area_id,
        }.items():
            setattr(parking_spaces_edited_record, key, value)

        db.commit()
        db.refresh(parking_spaces_edited_record)

        parking_spaces_edited_record = (
            parking_spaces_edited_record.to_dict()
            if hasattr(parking_spaces_edited_record, "to_dict")
            else vars(parking_spaces_edited_record)
        )
    res = {
        "parking_spaces_edited_record": parking_spaces_edited_record,
    }
    return res


async def delete_parking_spaces_id(db: Session, id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spaces_deleted = record_to_delete.to_dict()
    else:
        parking_spaces_deleted = record_to_delete
    res = {
        "parking_spaces_deleted": parking_spaces_deleted,
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )
    res = {
        "vehicles_all": vehicles_all,
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "vehicles_one": vehicles_one,
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    license_plate: str = raw_data.license_plate
    vehicle_type: str = raw_data.vehicle_type

    record_to_be_added = {"vehicle_type": vehicle_type, "license_plate": license_plate}
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "vehicles_inserted_record": vehicles_inserted_record,
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    license_plate: str = raw_data.license_plate
    vehicle_type: str = raw_data.vehicle_type

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "vehicle_type": vehicle_type,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )
    res = {
        "vehicles_edited_record": vehicles_edited_record,
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete
    res = {
        "vehicles_deleted": vehicles_deleted,
    }
    return res


async def get_parking_sessions(db: Session):

    query = db.query(models.ParkingSessions)

    parking_sessions_all = query.all()
    parking_sessions_all = (
        [new_data.to_dict() for new_data in parking_sessions_all]
        if parking_sessions_all
        else parking_sessions_all
    )
    res = {
        "parking_sessions_all": parking_sessions_all,
    }
    return res


async def get_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    parking_sessions_one = query.first()

    parking_sessions_one = (
        (
            parking_sessions_one.to_dict()
            if hasattr(parking_sessions_one, "to_dict")
            else vars(parking_sessions_one)
        )
        if parking_sessions_one
        else parking_sessions_one
    )

    res = {
        "parking_sessions_one": parking_sessions_one,
    }
    return res


async def post_parking_sessions(db: Session, raw_data: schemas.PostParkingSessions):
    vehicle_id: int = raw_data.vehicle_id
    parking_space_id: int = raw_data.parking_space_id
    arrival_time: str = raw_data.arrival_time
    departure_time: str = raw_data.departure_time

    record_to_be_added = {
        "vehicle_id": vehicle_id,
        "arrival_time": arrival_time,
        "departure_time": departure_time,
        "parking_space_id": parking_space_id,
    }
    new_parking_sessions = models.ParkingSessions(**record_to_be_added)
    db.add(new_parking_sessions)
    db.commit()
    db.refresh(new_parking_sessions)
    parking_sessions_inserted_record = new_parking_sessions.to_dict()

    res = {
        "parking_sessions_inserted_record": parking_sessions_inserted_record,
    }
    return res


async def put_parking_sessions_id(db: Session, raw_data: schemas.PutParkingSessionsId):
    id: int = raw_data.id
    vehicle_id: int = raw_data.vehicle_id
    parking_space_id: int = raw_data.parking_space_id
    arrival_time: str = raw_data.arrival_time
    departure_time: str = raw_data.departure_time

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))
    parking_sessions_edited_record = query.first()

    if parking_sessions_edited_record:
        for key, value in {
            "id": id,
            "vehicle_id": vehicle_id,
            "arrival_time": arrival_time,
            "departure_time": departure_time,
            "parking_space_id": parking_space_id,
        }.items():
            setattr(parking_sessions_edited_record, key, value)

        db.commit()
        db.refresh(parking_sessions_edited_record)

        parking_sessions_edited_record = (
            parking_sessions_edited_record.to_dict()
            if hasattr(parking_sessions_edited_record, "to_dict")
            else vars(parking_sessions_edited_record)
        )
    res = {
        "parking_sessions_edited_record": parking_sessions_edited_record,
    }
    return res


async def delete_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_sessions_deleted = record_to_delete.to_dict()
    else:
        parking_sessions_deleted = record_to_delete
    res = {
        "parking_sessions_deleted": parking_sessions_deleted,
    }
    return res
