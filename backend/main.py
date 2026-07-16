# -*- coding: utf-8 -*-
"""
FastAPI 入口：创建应用、挂载路由、启动时初始化数据库与种子数据。
运行方式：
  cd backend
  pip install -r requirements.txt
  uvicorn main:app --reload --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from database import Base, engine, SessionLocal
from seed import seed_data
from routers import auth, registrations, breeds

# 创建表
Base.metadata.create_all(bind=engine)

# 写入种子数据
db = SessionLocal()
try:
    seed_data(db)
finally:
    db.close()

app = FastAPI(
    title="狗狗洗浴卡 — 洗浴登记 API",
    version="1.0.0",
    description="客服后台洗浴登记、核销、历史补录接口",
)

# 允许小程序 / 本地开发跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载路由
app.include_router(auth.router)
app.include_router(registrations.router)
app.include_router(breeds.router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """参数校验失败，统一返回 422 + 业务错误码"""
    # 提取第一条错误信息，尽量友好
    errors = exc.errors()
    msg = "参数校验失败"
    if errors:
        first = errors[0]
        loc = first.get("loc", ())
        field = loc[-1] if loc else ""
        detail = first.get("msg", "")
        # Pydantic 自定义 ValueError 的 msg 通常已是中文
        if detail:
            msg = f"{detail}" if not field else f"{field}: {detail}"
    return JSONResponse(
        status_code=422,
        content={"code": 40001, "message": msg, "data": None},
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """全局兜底：未捕获异常转 500（HTTPException 由下方专用处理器处理）"""
    from fastapi import HTTPException as FastAPIHTTPException

    # 避免吞掉 HTTPException（少数路由下可能走到此处）
    if isinstance(exc, FastAPIHTTPException):
        if isinstance(exc.detail, dict):
            return JSONResponse(status_code=exc.status_code, content=exc.detail)
        return JSONResponse(
            status_code=exc.status_code,
            content={"code": exc.status_code, "message": str(exc.detail), "data": None},
        )
    return JSONResponse(
        status_code=500,
        content={"code": 50001, "message": "服务器内部错误", "data": None},
    )


@app.get("/")
def root():
    """健康检查"""
    return {
        "code": 0,
        "message": "狗狗洗浴卡 API 运行中",
        "data": {"docs": "/docs"},
    }
