# 洗浴卡后台 — UI Design System

| 项目 | 内容 |
|------|------|
| 日期 | 2026-07-15 |
| 平台 | 微信小程序（原生） |
| 风格 | Soft UI Evolution + Pet Tech |
| 参考 | ui-ux-pro-max（Pet Tech / Soft UI / Veterinary warm） |

## 视觉方向

- 暖橙主色，奶油底；圆角卡片 + 轻阴影
- 大触控目标（按钮约 96rpx 高）
- 宠物友好、偏服务后台而非深色仪表盘

## Tokens

| Token | Value |
|------|------|
| primary | `#FF7A45` |
| primary-dark | `#E85F2A` |
| bg | `#FFF7F2` |
| card | `#FFFFFF` |
| text | `#2C2A28` |
| secondary | `#8B8680` |
| success | `#2FBF71` |
| danger | `#FF5A5F` |
| radius-lg | `28rpx` |
| badge columns | **4 / row** |

## 页面重点

1. **登录**：暖色渐变 + Logo 浮块 + 圆角表单卡  
2. **首页**：橙红 Hero 问候条 + 大入口卡  
3. **客户**：宠物头像气泡 + 购买/已用/剩余三栏  
4. **详情**：信息卡 + 渐变徽章墙  
5. **补录**：剩余次数横幅 + 软删除按钮  

## 状态

- Loading / Empty：居中图标 + 文案  
- Primary disabled：灰底无阴影  
- 表单 error：红边 + 浅红底  

## 无障碍

- 主文案与底色对比 ≥ AA  
- 触控区域 ≥ 88rpx  
- 弹窗确认色与主色一致 `#FF7A45`
