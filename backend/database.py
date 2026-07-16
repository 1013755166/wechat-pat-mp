# -*- coding: utf-8 -*-
"""
数据库连接与会话管理
使用 SQLite，开箱即用，无需额外安装数据库服务。
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite 数据库文件，存放在 backend 目录下
SQLALCHEMY_DATABASE_URL = "sqlite:///./bath_card.db"

# check_same_thread=False 是 SQLite 在多线程（FastAPI）下的必要配置
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# 会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM 模型基类
Base = declarative_base()


def get_db():
    """FastAPI 依赖注入：为每个请求提供一个数据库会话，请求结束后自动关闭。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
