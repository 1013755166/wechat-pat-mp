# -*- coding: utf-8 -*-
"""
通用工具函数：ID 生成、时间格式化、徽章构建等。
"""

import uuid
from datetime import datetime
from typing import List, Optional

from models import BathRecord, BathRegistration
from schemas import BadgeItem


def generate_id(prefix: str) -> str:
    """生成带前缀的唯一 ID，如 reg_20260715200101_a1b2c3d4"""
    now = datetime.now()
    ts = now.strftime("%Y%m%d%H%M%S")
    # 使用 uuid 短码，避免批量补录时同一微秒撞 ID
    short = uuid.uuid4().hex[:8]
    return f"{prefix}_{ts}_{short}"


def format_datetime(dt: Optional[datetime]) -> Optional[str]:
    """格式化为 YYYY-MM-DD HH:mm:ss"""
    if dt is None:
        return None
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def format_display_date(dt: Optional[datetime]) -> Optional[str]:
    """格式化为中文展示：YYYY年MM月DD日"""
    if dt is None:
        return None
    return dt.strftime("%Y年%m月%d日")


def mask_phone(phone: str) -> str:
    """手机号脱敏：138****8000"""
    if not phone or len(phone) < 7:
        return phone
    return phone[:3] + "****" + phone[-4:]


def build_badges(
    total_count: int, records: List[BathRecord]
) -> List[BadgeItem]:
    """
    根据购买次数和已有记录构建徽章列表。
    数组长度 = total_count，未使用的徽章 status=unused。
    """
    # 按序号建立映射
    record_map = {r.sequence_no: r for r in records}

    badges: List[BadgeItem] = []
    for i in range(1, total_count + 1):
        rec = record_map.get(i)
        if rec:
            badges.append(
                BadgeItem(
                    sequence_no=i,
                    status="used",
                    bath_time=format_datetime(rec.bath_time),
                    display_date=format_display_date(rec.bath_time),
                    source=rec.source,
                )
            )
        else:
            badges.append(
                BadgeItem(
                    sequence_no=i,
                    status="unused",
                    bath_time=None,
                    display_date=None,
                    source=None,
                )
            )
    return badges


def build_detail(reg: BathRegistration) -> dict:
    """将登记主表组装成详情响应字典（含脱敏手机号与徽章）"""
    remaining = reg.total_count - reg.used_count
    badges = build_badges(reg.total_count, list(reg.records))
    return {
        "id": reg.id,
        "owner_name": reg.owner_name,
        "wechat_id": reg.wechat_id,
        "phone": mask_phone(reg.phone),
        "pet_name": reg.pet_name,
        "pet_type": reg.pet_type,
        "breed": reg.breed,
        "hair_type": reg.hair_type,
        "dog_size": reg.dog_size,
        "total_count": reg.total_count,
        "used_count": reg.used_count,
        "remaining_count": remaining,
        "remark": reg.remark,
        "created_at": format_datetime(reg.created_at),
        "badges": [b.model_dump() for b in badges],
    }
