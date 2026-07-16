# 狗狗洗浴卡 — 洗浴登记系统

客服后台：新建登记、现场核销、历史补录。  
前端 uni-app（微信小程序）+ 后端 FastAPI + SQLite。

## 目录结构

```
pythontest/
├── backend/          # FastAPI 后端
├── frontend/         # uni-app 前端
└── docs/             # 设计文档
```

## 一、启动后端

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

- 接口文档：http://127.0.0.1:8000/docs  
- 测试账号：`service001` / `123456`

## 二、启动前端（推荐：原生小程序）

**请用微信开发者工具直接打开 `miniprogram` 目录**（不要打开 `frontend`）。

1. 打开微信开发者工具 → 导入项目  
2. 目录选择：`pythontest/miniprogram`  
3. AppID 可用「测试号」或游客模式  
4. 详情 → 本地设置 → 勾选 **不校验合法域名、web-view（业务域名）、TLS 版本以及 HTTPS 证书**  
5. 确保后端已启动（`http://127.0.0.1:8000`）  
6. 登录账号：`service001` / `123456`

### API 地址配置

编辑 `miniprogram/app.js` 里的 `baseUrl`：

- 模拟器：`http://127.0.0.1:8000`  
- 真机：改为电脑局域网 IP，如 `http://192.168.1.100:8000`

> 说明：`frontend/` 是 uni-app 源码，不能直接丢进微信开发者工具；日常开发请用 `miniprogram/`。

## 三、主要页面

| 页面 | 说明 |
|------|------|
| 登录 | 账号密码 → JWT |
| 首页 | 洗浴登记入口 |
| 客户 | 简单客户列表，点进详情 |
| 新建登记 | 用户/宠物/购买信息 |
| 详情 | 徽章墙（一行 4 个）+ 现场洗浴 |
| 补录 | 批量补录历史日期（≤今天） |

## 四、徽章规则

- 数量 = 购买次数，**一行 4 个**  
- 未使用：灰色 + 序号  
- 已使用：橙色 `#FF9500` + 「YYYY年MM月DD日」
