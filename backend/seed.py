# -*- coding: utf-8 -*-
"""
预置测试客服账号与宠物品种数据。
首次启动时自动写入，已存在则跳过。
"""

from sqlalchemy.orm import Session

from auth import hash_password
from models import PetBreed, Staff


# 测试客服账号：service001 / 123456
DEFAULT_STAFF = {
    "id": "staff_001",
    "username": "service001",
    "password": "123456",
    "name": "客服A",
}

# 常见犬种 / 猫种
DOG_BREEDS = [
    "金毛",
    "泰迪",
    "比熊",
    "柯基",
    "哈士奇",
    "拉布拉多",
    "萨摩耶",
    "边境牧羊犬",
    "博美",
    "柴犬",
    "法斗",
    "德牧",
    "雪纳瑞",
    "约克夏",
    "其他",
]

CAT_BREEDS = [
    "英短",
    "美短",
    "布偶",
    "暹罗",
    "波斯",
    "加菲",
    "狸花",
    "橘猫",
    "缅因",
    "折耳",
    "其他",
]


def seed_data(db: Session) -> None:
    """初始化种子数据：客服账号 + 品种列表"""

    # 客服账号
    existing = db.query(Staff).filter(Staff.username == DEFAULT_STAFF["username"]).first()
    if not existing:
        staff = Staff(
            id=DEFAULT_STAFF["id"],
            username=DEFAULT_STAFF["username"],
            password_hash=hash_password(DEFAULT_STAFF["password"]),
            name=DEFAULT_STAFF["name"],
        )
        db.add(staff)

    # 犬种
    for i, name in enumerate(DOG_BREEDS, start=1):
        breed_id = f"dog_{i}"
        if not db.query(PetBreed).filter(PetBreed.id == breed_id).first():
            db.add(PetBreed(id=breed_id, name=name, pet_type="dog"))

    # 猫种
    for i, name in enumerate(CAT_BREEDS, start=1):
        breed_id = f"cat_{i}"
        if not db.query(PetBreed).filter(PetBreed.id == breed_id).first():
            db.add(PetBreed(id=breed_id, name=name, pet_type="cat"))

    db.commit()
