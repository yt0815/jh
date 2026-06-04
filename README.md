# 社团管理系统（前后端一体）

这是一个可直接运行的完整项目：

- 后端：Spring Boot 3 + Spring Security + JWT + JPA
- 前端：React + Vite
- 默认数据库：H2（内存）
- 可切换数据库：MySQL

## 目录结构

```text
.
├─src/                # 后端代码
├─frontend/           # 前端代码
├─pom.xml             # 后端 Maven 配置
└─start-all.ps1       # 一键启动前后端脚本
```

## 环境要求

- Java 17+（本项目已兼容你当前的 JDK 24）
- Maven 3.9+
- Node.js 18+

## 一键启动（推荐）

在项目根目录执行：

```powershell
.\start-all.ps1
```

启动后访问：

- 前端：http://localhost:5173
- 后端：http://localhost:18080

## 手动启动

### 1) 后端

```powershell
mvn clean package
java -jar target/club-manage-system-1.0.0.jar --server.port=18080
```

### 2) 前端

```powershell
cd frontend
npm install
npm run dev -- --host 0.0.0.0
```

前端已配置 Vite 代理：`/api/* -> http://localhost:18080`

## 默认账号

- 管理员：admin / admin123
- 社长：president1 / 123456
- 成员：member1 / 123456

## 常用接口（前缀 `/api`）

- 认证
  - `POST /auth/register`
  - `POST /auth/login`
- 用户
  - `GET /users/me`
- 社团
  - `POST /clubs`
  - `GET /clubs`
  - `GET /clubs/{clubId}`
  - `GET /clubs/{clubId}/members`
  - `POST /clubs/{clubId}/join-requests`
  - `GET /clubs/{clubId}/join-requests/pending`
  - `POST /clubs/{clubId}/join-requests/{requestId}/audit`
- 活动
  - `POST /activities`
  - `GET /activities/upcoming`
  - `GET /activities/club/{clubId}`
  - `POST /activities/{activityId}/signup`
- 公告
  - `POST /announcements`
  - `GET /announcements/club/{clubId}`
- 管理员
  - `GET /admin/users`
  - `PUT /admin/users/{userId}/role`
  - `PUT /admin/users/{userId}/status`

## 认证方式

除 `/api/auth/**` 外，其他接口都需要请求头：

```text
Authorization: Bearer <token>
```

## MySQL 配置（可选）

1. 创建数据库：`club_system`
2. 修改 `src/main/resources/application-mysql.yml` 中账号密码
3. 以 MySQL profile 启动：

```powershell
mvn spring-boot:run -Dspring-boot.run.profiles=mysql
```
