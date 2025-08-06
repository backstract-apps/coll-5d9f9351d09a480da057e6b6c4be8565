from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/parking_areas/')
async def get_parking_areas(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_areas(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_areas/id')
async def get_parking_areas_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_areas_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_areas/')
async def post_parking_areas(raw_data: schemas.PostParkingAreas, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_areas(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_areas/id/')
async def put_parking_areas_id(raw_data: schemas.PutParkingAreasId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_areas_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_areas/id')
async def delete_parking_areas_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_areas_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/')
async def get_parking_spaces(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/id')
async def get_parking_spaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_spaces/')
async def post_parking_spaces(raw_data: schemas.PostParkingSpaces, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_spaces(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_spaces/id/')
async def put_parking_spaces_id(raw_data: schemas.PutParkingSpacesId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_spaces_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_spaces/id')
async def delete_parking_spaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_spaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/')
async def get_vehicles(db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/id')
async def get_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vehicles/')
async def post_vehicles(raw_data: schemas.PostVehicles, db: Session = Depends(get_db)):
    try:
        return await service.post_vehicles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vehicles/id/')
async def put_vehicles_id(raw_data: schemas.PutVehiclesId, db: Session = Depends(get_db)):
    try:
        return await service.put_vehicles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vehicles/id')
async def delete_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_sessions/')
async def get_parking_sessions(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_sessions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_sessions/id')
async def get_parking_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_sessions/')
async def post_parking_sessions(raw_data: schemas.PostParkingSessions, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_sessions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_sessions/id/')
async def put_parking_sessions_id(raw_data: schemas.PutParkingSessionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_sessions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_sessions/id')
async def delete_parking_sessions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_sessions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

