# 狗狗洗浴卡登记系统 — 设计文档

| 项目 | 内容 |
|------|------|
| 日期 | 2026-07-15 |
| 状态 | 已确认 |
| 变更 | 徽章布局由一行 3 个改为 **一行 4 个** |

## 1. 技术栈

| 层 | 技术 |
|------|------|
| 前端 | uni-app（Vue 3），编译为微信小程序 |
| 后端 | FastAPI（Python） |
| 数据库 | SQLite |
| 鉴权 | JWT Bearer Token |

## 2. 本期范围

**做：**

- P-00 登录、P-01 首页（tabBar）、简单客户列表、我的
- P-02 新建登记（品种下拉、表单校验）
- P-03 详情（徽章墙一行 4 个、现场核销二次确认、手机号脱敏）
- P-04 历史补录（日期 ≤ 今天、卡片增删规则）
- 后端 7 个核心接口 + 客户列表 + 预置账号/品种

**不做（二期）：** 客户搜索补录增强、登记信息编辑、定制插画徽章。

## 3. 徽章规则（已确认变更）

- 数量 = `total_count`
- **一行 4 个**（如 12 次 = 3 行）
- 未使用：`#E5E5E5` + 序号
- 已使用：主色 `#FF9500` + 「YYYY年MM月DD日」
- 排序：从左到右、从上到下，对应第 1~N 次

## 4. 接口清单

1. `POST /api/v1/admin/auth/login`
2. `POST /api/v1/admin/bath/registrations`
3. `GET /api/v1/admin/bath/registrations`（客户列表）
4. `GET /api/v1/admin/bath/registrations/{id}`
5. `POST /api/v1/admin/bath/registrations/{id}/consume`
6. `POST /api/v1/admin/bath/registrations/{id}/history`
7. `GET /api/v1/admin/bath/registrations/{id}/history/prefill`
8. `GET /api/v1/admin/pet/breeds`

## 5. 数据模型

- `staff`：客服账号
- `bath_registrations`：登记主表
- `bath_records`：洗浴记录（`registration_id + sequence_no` 唯一）
- `pet_breeds`：品种

## 6. 关键业务规则

- 现场核销：序号 = `used_count + 1`，时间服务端生成
- 补录：从 `used_count+1` 连续递增；总数 ≤ 剩余；日期 ≤ 今天
- 次数用尽后【洗浴】置灰（40901）
- Token 过期跳登录

## 7. 预置数据

- 账号：`service001` / `123456`（客服A）
- 犬/猫常用品种若干

## 8. 项目结构

见仓库 `backend/` 与 `frontend/`；运行说明见根目录 `README.md`。
