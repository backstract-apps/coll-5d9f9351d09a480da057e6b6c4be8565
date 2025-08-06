from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingAreas(BaseModel):
    name: Optional[str]=None


class ReadParkingAreas(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    parking_area_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None


class ReadParkingSpaces(BaseModel):
    parking_area_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None


class ReadVehicles(BaseModel):
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None


class ReadParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    arrival_time: Optional[Any]=None
    departure_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingAreas(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingAreasId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpaces(BaseModel):
    parking_area_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PutParkingSpacesId(BaseModel):
    id: Optional[int]=None
    parking_area_id: Optional[int]=None
    space_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    license_plate: Optional[str]=None
    vehicle_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSessionsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    arrival_time: Optional[str]=None
    departure_time: Optional[str]=None

    class Config:
        from_attributes = True

