# -*- coding: utf-8 -*-
"""
宠物品种列表接口。
"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from auth import get_current_staff
from database import get_db
from models import PetBreed, Staff

router = APIRouter(prefix="/api/v1/admin/pet", tags=["宠物"])


@router.get("/breeds")
def list_breeds(
    pet_type: str = Query(..., description="cat 或 dog"),
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """按宠物类型获取品种列表"""
    if pet_type not in ("cat", "dog"):
        return {
            "code": 40001,
            "message": "pet_type 必须为 cat 或 dog",
            "data": None,
        }

    breeds = (
        db.query(PetBreed)
        .filter(PetBreed.pet_type == pet_type)
        .order_by(PetBreed.name)
        .all()
    )
    return {
        "code": 0,
        "message": "success",
        "data": {
            "list": [{"id": b.id, "name": b.name} for b in breeds],
        },
    }
