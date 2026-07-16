# -*- coding: utf-8 -*-
"""
Pydantic 请求/响应模型，对应需求文档第八章接口约定。
"""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, field_validator
import re


# ---------- 统一响应结构 ----------

class ApiResponse(BaseModel):
    """统一 API 响应包装"""

    code: int = 0
    message: str = "success"
    data: Optional[object] = None


# ---------- 登录 ----------

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1, description="登录账号")
    password: str = Field(..., min_length=1, description="登录密码")


class StaffInfo(BaseModel):
    id: str
    name: str


class LoginResponse(BaseModel):
    token: str
    expires_in: int
    staff: StaffInfo


# ---------- 创建登记 ----------

class CreateRegistrationRequest(BaseModel):
    owner_name: str = Field(..., min_length=1, max_length=20, description="主人姓名")
    wechat_id: Optional[str] = Field(None, max_length=50, description="微信号")
    phone: str = Field(..., description="电话号码")
    pet_name: str = Field(..., min_length=1, max_length=20, description="宠物名")
    pet_type: str = Field(..., description="猫/狗：cat/dog")
    breed: str = Field(..., min_length=1, description="品种")
    hair_type: str = Field(..., description="长毛/短毛：long/short")
    dog_size: Optional[str] = Field(None, description="大型/小型：large/small")
    total_count: int = Field(..., ge=1, le=99, description="购买次数")
    remark: Optional[str] = Field(None, max_length=200, description="备注")

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        if not re.fullmatch(r"1\d{10}", v):
            raise ValueError("请输入正确的11位手机号")
        return v

    @field_validator("pet_type")
    @classmethod
    def validate_pet_type(cls, v: str) -> str:
        if v not in ("cat", "dog"):
            raise ValueError("pet_type 必须为 cat 或 dog")
        return v

    @field_validator("hair_type")
    @classmethod
    def validate_hair_type(cls, v: str) -> str:
        if v not in ("long", "short"):
            raise ValueError("hair_type 必须为 long 或 short")
        return v

    @field_validator("dog_size")
    @classmethod
    def validate_dog_size(cls, v: Optional[str]) -> Optional[str]:
        if v is not None and v not in ("large", "small"):
            raise ValueError("dog_size 必须为 large 或 small")
        return v


class CreateRegistrationResponse(BaseModel):
    id: str
    owner_name: str
    phone: str
    pet_name: str
    total_count: int
    used_count: int
    created_at: str


# ---------- 徽章 ----------

class BadgeItem(BaseModel):
    sequence_no: int
    status: str  # used / unused
    bath_time: Optional[str] = None
    display_date: Optional[str] = None
    source: Optional[str] = None  # live / history / null


# ---------- 登记详情 ----------

class RegistrationDetail(BaseModel):
    id: str
    owner_name: str
    wechat_id: Optional[str] = None
    phone: str
    pet_name: str
    pet_type: str
    breed: str
    hair_type: str
    dog_size: Optional[str] = None
    total_count: int
    used_count: int
    remaining_count: int
    remark: Optional[str] = None
    created_at: str
    badges: List[BadgeItem]


# ---------- 现场核销响应 ----------

class ConsumeResponse(BaseModel):
    id: str
    registration_id: str
    sequence_no: int
    bath_time: str
    display_date: str
    source: str
    owner_name: str
    pet_name: str
    used_count: int
    remaining_count: int


# ---------- 批量补录 ----------

class HistoryRecordItem(BaseModel):
    sequence_no: int = Field(..., ge=1, description="第几次")
    bath_time: str = Field(..., description="洗浴日期 YYYY-MM-DD")


class HistoryRequest(BaseModel):
    records: List[HistoryRecordItem] = Field(..., min_length=1)


class HistoryRecordResult(BaseModel):
    id: str
    sequence_no: int
    bath_time: str
    display_date: str
    source: str


class HistoryResponse(BaseModel):
    registration_id: str
    created_count: int
    used_count: int
    remaining_count: int
    records: List[HistoryRecordResult]


# ---------- 补录页预填 ----------

class PrefillResponse(BaseModel):
    registration_id: str
    total_count: int
    used_count: int
    remaining_count: int
    next_sequence_no: int
    max_add_count: int


# ---------- 品种 ----------

class BreedItem(BaseModel):
    id: str
    name: str


class BreedListResponse(BaseModel):
    list: List[BreedItem]


# ---------- 客户列表（简单版） ----------

class CustomerListItem(BaseModel):
    id: str
    owner_name: str
    phone: str
    pet_name: str
    pet_type: str
    breed: str
    total_count: int
    used_count: int
    remaining_count: int
    created_at: str


class CustomerListResponse(BaseModel):
    list: List[CustomerListItem]
    total: int
