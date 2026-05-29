# 第 1 周工作总结

## 已完成

- 设计并实现了用户认证模块 (JWT)
- 修复了 3 个生产环境的 bug
  - 数据库连接池泄漏
  - 邮件发送重复问题
  - 登录日志记录缺失

## 进行中

- 开始重构旧版订单服务
- 准备技术分享会 PPT

## 下周计划

- 完成订单服务重构
- 给新人做 code review
- 整理 API 文档

## 遇到的问题

1. JWT token 刷新机制的设计，最终采用了 short-lived access token + long-lived refresh token 方案
2. 生产环境内存占用过高，原因是日志模块配置了 `DEBUG=true`，已经修复
