# -*- coding: utf-8 -*-
"""
数据库 ORM 模型：客服账号、洗浴登记主表、洗浴记录表、宠物品种表。
"""

from datetime import datetime

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Index,
)
from sqlalchemy.orm import relationship

from database import Base


class Staff(Base):
    """客服账号表"""

    __tablename__ = "staff"

    id = Column(String(64), primary_key=True, comment="客服 ID")
    username = Column(String(50), unique=True, nullable=False, comment="登录账号")
    password_hash = Column(String(128), nullable=False, comment="密码哈希")
    name = Column(String(50), nullable=False, comment="客服姓名")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")


class BathRegistration(Base):
    """洗浴登记主表"""

    __tablename__ = "bath_registrations"

    id = Column(String(64), primary_key=True, comment="登记 ID")
    owner_name = Column(String(20), nullable=False, comment="主人姓名")
    wechat_id = Column(String(50), nullable=True, comment="微信号")
    phone = Column(String(11), nullable=False, comment="电话号码")
    pet_name = Column(String(20), nullable=False, comment="宠物名")
    pet_type = Column(String(10), nullable=False, comment="猫/狗：cat/dog")
    breed = Column(String(50), nullable=False, comment="品种")
    hair_type = Column(String(10), nullable=False, comment="长毛/短毛：long/short")
    dog_size = Column(String(10), nullable=True, comment="大型/小型：large/small，猫为空")
    total_count = Column(Integer, nullable=False, comment="购买次数")
    used_count = Column(Integer, nullable=False, default=0, comment="已使用次数")
    remark = Column(Text, nullable=True, comment="备注")
    created_by = Column(String(64), nullable=False, comment="登记客服 ID")
    created_at = Column(DateTime, default=datetime.now, comment="登记时间")
    updated_at = Column(
        DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间"
    )

    # 关联洗浴记录
    records = relationship(
        "BathRecord",
        back_populates="registration",
        order_by="BathRecord.sequence_no",
        cascade="all, delete-orphan",
    )

    __table_args__ = (Index("ix_bath_registrations_phone", "phone"),)


class BathRecord(Base):
    """洗浴记录表（每次核销/补录一条）"""

    __tablename__ = "bath_records"

    id = Column(String(64), primary_key=True, comment="记录 ID")
    registration_id = Column(
        String(64),
        ForeignKey("bath_registrations.id"),
        nullable=False,
        comment="关联登记主表",
    )
    sequence_no = Column(Integer, nullable=False, comment="第几次（1~N）")
    bath_time = Column(DateTime, nullable=False, comment="洗浴时间")
    source = Column(String(10), nullable=False, comment="来源：live/history")
    created_by = Column(String(64), nullable=False, comment="操作客服 ID")
    created_at = Column(DateTime, default=datetime.now, comment="记录创建时间")

    registration = relationship("BathRegistration", back_populates="records")

    __table_args__ = (
        UniqueConstraint(
            "registration_id", "sequence_no", name="uq_registration_sequence"
        ),
    )


class PetBreed(Base):
    """宠物品种表"""

    __tablename__ = "pet_breeds"

    id = Column(String(64), primary_key=True, comment="品种 ID")
    name = Column(String(50), nullable=False, comment="品种名称")
    pet_type = Column(String(10), nullable=False, comment="适用类型：cat/dog")
