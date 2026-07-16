# -*- coding: utf-8 -*-
"""
洗浴登记路由：创建登记、详情、现场核销、批量补录、补录预填、客户列表。
"""

from datetime import datetime, date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from auth import get_current_staff
from database import get_db
from models import BathRecord, BathRegistration, Staff
from schemas import (
    CreateRegistrationRequest,
    HistoryRequest,
)
from utils import (
    build_detail,
    format_datetime,
    format_display_date,
    generate_id,
)

router = APIRouter(prefix="/api/v1/admin/bath", tags=["洗浴登记"])


def _biz_error(http_status: int, code: int, message: str):
    """抛出业务错误，保持与需求文档统一响应结构"""
    raise HTTPException(
        status_code=http_status,
        detail={"code": code, "message": message, "data": None},
    )


def _get_registration_or_404(db: Session, reg_id: str) -> BathRegistration:
    """获取登记记录，不存在则 404"""
    reg = db.query(BathRegistration).filter(BathRegistration.id == reg_id).first()
    if not reg:
        _biz_error(404, 40401, "登记记录不存在")
    return reg


@router.post("/registrations")
def create_registration(
    body: CreateRegistrationRequest,
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """创建洗浴登记"""
    # 狗必须填写大型/小型；猫时清空 dog_size
    if body.pet_type == "dog":
        if not body.dog_size:
            _biz_error(422, 40001, "选择狗时必须填写是否大型犬")
    else:
        body.dog_size = None

    reg_id = generate_id("reg")
    now = datetime.now()
    reg = BathRegistration(
        id=reg_id,
        owner_name=body.owner_name,
        wechat_id=body.wechat_id,
        phone=body.phone,
        pet_name=body.pet_name,
        pet_type=body.pet_type,
        breed=body.breed,
        hair_type=body.hair_type,
        dog_size=body.dog_size,
        total_count=body.total_count,
        used_count=0,
        remark=body.remark,
        created_by=staff.id,
        created_at=now,
        updated_at=now,
    )
    db.add(reg)
    db.commit()
    db.refresh(reg)

    return {
        "code": 0,
        "message": "success",
        "data": {
            "id": reg.id,
            "owner_name": reg.owner_name,
            "phone": reg.phone,
            "pet_name": reg.pet_name,
            "total_count": reg.total_count,
            "used_count": reg.used_count,
            "created_at": format_datetime(reg.created_at),
        },
    }


@router.get("/registrations")
def list_registrations(
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
    page: int = 1,
    page_size: int = 50,
):
    """客户列表（简单版）：按创建时间倒序"""
    if page < 1:
        page = 1
    if page_size < 1 or page_size > 100:
        page_size = 50

    query = db.query(BathRegistration).order_by(BathRegistration.created_at.desc())
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    result = []
    for reg in items:
        result.append(
            {
                "id": reg.id,
                "owner_name": reg.owner_name,
                "phone": reg.phone[:3] + "****" + reg.phone[-4:]
                if len(reg.phone) >= 7
                else reg.phone,
                "pet_name": reg.pet_name,
                "pet_type": reg.pet_type,
                "breed": reg.breed,
                "total_count": reg.total_count,
                "used_count": reg.used_count,
                "remaining_count": reg.total_count - reg.used_count,
                "created_at": format_datetime(reg.created_at),
            }
        )

    return {
        "code": 0,
        "message": "success",
        "data": {"list": result, "total": total},
    }


@router.get("/registrations/{reg_id}")
def get_registration(
    reg_id: str,
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """获取登记详情（含徽章列表）"""
    reg = _get_registration_or_404(db, reg_id)
    return {"code": 0, "message": "success", "data": build_detail(reg)}


@router.post("/registrations/{reg_id}/consume")
def consume_bath(
    reg_id: str,
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """
    现场洗浴核销：每次仅核销 1 次。
    洗浴时间由服务端取当前时间；使用行锁防止并发超卖。
    """
    # with_for_update 在 SQLite 上退化为一写锁语义，配合事务仍可防并发
    reg = (
        db.query(BathRegistration)
        .filter(BathRegistration.id == reg_id)
        .with_for_update()
        .first()
    )
    if not reg:
        _biz_error(404, 40401, "登记记录不存在")

    if reg.used_count >= reg.total_count:
        _biz_error(409, 40901, "洗浴次数已用完")

    sequence_no = reg.used_count + 1
    now = datetime.now()
    record_id = generate_id("bath")

    record = BathRecord(
        id=record_id,
        registration_id=reg.id,
        sequence_no=sequence_no,
        bath_time=now,
        source="live",
        created_by=staff.id,
        created_at=now,
    )
    reg.used_count = sequence_no
    reg.updated_at = now

    db.add(record)
    db.commit()
    db.refresh(record)
    db.refresh(reg)

    return {
        "code": 0,
        "message": "success",
        "data": {
            "id": record.id,
            "registration_id": reg.id,
            "sequence_no": sequence_no,
            "bath_time": format_datetime(now),
            "display_date": format_display_date(now),
            "source": "live",
            "owner_name": reg.owner_name,
            "pet_name": reg.pet_name,
            "used_count": reg.used_count,
            "remaining_count": reg.total_count - reg.used_count,
        },
    }


@router.get("/registrations/{reg_id}/history/prefill")
def history_prefill(
    reg_id: str,
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """获取补录页初始数据：剩余可补录次数、下一序号"""
    reg = _get_registration_or_404(db, reg_id)
    remaining = reg.total_count - reg.used_count
    return {
        "code": 0,
        "message": "success",
        "data": {
            "registration_id": reg.id,
            "total_count": reg.total_count,
            "used_count": reg.used_count,
            "remaining_count": remaining,
            "next_sequence_no": reg.used_count + 1,
            "max_add_count": remaining,
        },
    }


@router.post("/registrations/{reg_id}/history")
def create_history(
    reg_id: str,
    body: HistoryRequest,
    db: Session = Depends(get_db),
    staff: Staff = Depends(get_current_staff),
):
    """批量补录历史洗浴记录"""
    reg = (
        db.query(BathRegistration)
        .filter(BathRegistration.id == reg_id)
        .with_for_update()
        .first()
    )
    if not reg:
        _biz_error(404, 40401, "登记记录不存在")

    remaining = reg.total_count - reg.used_count
    if remaining <= 0:
        _biz_error(409, 40901, "洗浴次数已用完")

    if len(body.records) > remaining:
        _biz_error(409, 40902, "补录次数不能超过剩余可用次数")

    # 校验序号：从 used_count+1 起连续递增、不重复
    expected_start = reg.used_count + 1
    seq_list = [r.sequence_no for r in body.records]
    if len(seq_list) != len(set(seq_list)):
        _biz_error(409, 40903, "序号冲突/已存在")

    for i, seq in enumerate(seq_list):
        if seq != expected_start + i:
            _biz_error(409, 40903, "序号必须从下一可用序号起连续递增")

    # 已存在的序号不可再补录
    existing = {
        r.sequence_no
        for r in db.query(BathRecord)
        .filter(BathRecord.registration_id == reg.id)
        .all()
    }
    for seq in seq_list:
        if seq in existing:
            _biz_error(409, 40903, "序号冲突/已存在")

    today = date.today()
    created_records = []
    now = datetime.now()

    for item in body.records:
        # 解析日期，不允许未来日期
        try:
            bath_date = datetime.strptime(item.bath_time, "%Y-%m-%d").date()
        except ValueError:
            _biz_error(422, 40001, "请选择洗浴时间（格式 YYYY-MM-DD）")

        if bath_date > today:
            _biz_error(422, 40001, "补录日期不能超过今天")

        bath_dt = datetime.combine(bath_date, datetime.min.time())
        record_id = generate_id("bath")
        record = BathRecord(
            id=record_id,
            registration_id=reg.id,
            sequence_no=item.sequence_no,
            bath_time=bath_dt,
            source="history",
            created_by=staff.id,
            created_at=now,
        )
        db.add(record)
        created_records.append(record)

    reg.used_count = reg.used_count + len(created_records)
    reg.updated_at = now
    db.commit()

    # 刷新后组装响应
    result_list = []
    for record in created_records:
        db.refresh(record)
        result_list.append(
            {
                "id": record.id,
                "sequence_no": record.sequence_no,
                "bath_time": format_datetime(record.bath_time),
                "display_date": format_display_date(record.bath_time),
                "source": "history",
            }
        )

    db.refresh(reg)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "registration_id": reg.id,
            "created_count": len(created_records),
            "used_count": reg.used_count,
            "remaining_count": reg.total_count - reg.used_count,
            "records": result_list,
        },
    }
