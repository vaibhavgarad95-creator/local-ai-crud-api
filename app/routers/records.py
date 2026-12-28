from app.core.security import verify_api_key
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.record import Record
from app.schemas.record import (
    RecordCreate,
    RecordResponse,
    RecordUpdate,
)

router = APIRouter(
    prefix="/records",
    tags=["Records"],
    dependencies=[Depends(verify_api_key)],
)


@router.post(
    "/",
    response_model=RecordResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_record(
    record_data: RecordCreate,
    db: Session = Depends(get_db),
):
    new_record = Record(**record_data.model_dump())

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record


@router.get("/", response_model=list[RecordResponse])
def get_records(db: Session = Depends(get_db)):
    statement = select(Record).order_by(Record.id)
    return db.scalars(statement).all()


@router.get("/{record_id}", response_model=RecordResponse)
def get_record(
    record_id: int,
    db: Session = Depends(get_db),
):
    record = db.get(Record, record_id)

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found",
        )

    return record


@router.put("/{record_id}", response_model=RecordResponse)
def update_record(
    record_id: int,
    record_data: RecordUpdate,
    db: Session = Depends(get_db),
):
    record = db.get(Record, record_id)

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found",
        )

    update_data = record_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(record, key, value)

    db.commit()
    db.refresh(record)

    return record


@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
):
    record = db.get(Record, record_id)

    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Record not found",
        )

    db.delete(record)
    db.commit()

    return {"message": "Record deleted successfully"}
