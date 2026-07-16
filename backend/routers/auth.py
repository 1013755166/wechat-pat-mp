# -*- coding: utf-8 -*-
"""
认证路由：客服登录接口。
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from auth import (
    ACCESS_TOKEN_EXPIRE_SECONDS,
    create_access_token,
    verify_password,
)
from database import get_db
from models import Staff
from schemas import LoginRequest, LoginResponse, StaffInfo

router = APIRouter(prefix="/api/v1/admin/auth", tags=["认证"])


@router.post("/login")
def login(body: LoginRequest, db: Session = Depends(get_db)):
    """客服登录，返回 JWT Token"""
    staff = db.query(Staff).filter(Staff.username == body.username).first()
    if not staff or not verify_password(body.password, staff.password_hash):
        raise HTTPException(
            status_code=401,
            detail={"code": 40101, "message": "账号或密码错误", "data": None},
        )

    token = create_access_token(staff.id, staff.username)
    data = LoginResponse(
        token=token,
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
        staff=StaffInfo(id=staff.id, name=staff.name),
    )
    return {"code": 0, "message": "success", "data": data.model_dump()}
