# opengauss-courseweb · 教务工作台

基于 **Go 标准库 + openGauss** 实现的轻量级学生选课与成绩管理系统。零外部 Web 框架，单二进制内嵌前端页面，支持选课登记、退课、成绩录入与审计追踪以及按学期课程统计。

> 完整的 openGauss 建库、迁移、存储过程/触发器补建、账号授权与常见问题排查，请查看详细部署文档：**[doc/deployment.md](doc/deployment.md)**。

---

## 核心功能

- **选课与成绩管理（`/`）**
  - 登记选课（防重复选课冲突提示、外键有效性校验）
  - 按学号、课程号、学期多条件组合筛选，支持点击表格标签一键筛选
  - 行内录入/修改成绩（0~100，最多两位小数），通过数据库存储过程 `lab1.set_enrollment_grade` 更新
  - 退课操作支持模态框二次确认，防止误删
- **成绩变更审计（`/history`）**
  - 改分时由 openGauss 触发器 `trg_enrollment_grade_audit` 自动记录原成绩、新成绩、操作账号与时间，页面倒序展示完整审计日志
- **学生与课程目录（`/catalog`）**
  - 支持按编号/姓名/课程名模糊查询，支持“全部 / 学生 / 课程”标签切换并一键跳转对应选课名单
- **课程成绩统计（`/stats`）**
  - 按学期汇总各课程的选课人数、已出分、待录入、平均分、最高分、最低分与及格率（60 分及以上），顶部展示学期总览 KPI

---

## 技术栈与架构特点

- **后端**：Go 1.25 标准库（`net/http`、`html/template`、`database/sql`、`embed`）+ `openGauss-connector-go-pq` 驱动
- **安全与健壮性**：
  - 启动期自动执行 `PingContext` 与 `store.Check`（核对表、视图、存储过程与触发器状态）
  - 内置 `http.NewCrossOriginProtection()` 跨站请求防护与 64KB 请求体上限（`http.MaxBytesHandler`）
  - 全链路 `context.Context` 透传与参数化 SQL 查询
- **前端**：服务端渲染 HTML 模板 + 原生 CSS/JS 渐进增强（通过 `//go:embed` 编译打包进单一可执行文件）

### 项目结构

```text
.
├── cmd/web/main.go                 # 程序入口：配置读取、连接池、启动自检、依赖装配
├── internal/
│   ├── usecase/                    # 核心领域模型、输入校验与存储接口定义
│   ├── store/opengauss/            # openGauss 数据访问实现、SQL 与错误码翻译
│   └── web/                        # HTTP 路由、表单处理、模板渲染与单元测试
├── ui/                             # 嵌入二进制的 HTML 模板与静态资源 (CSS / JS)
└── doc/
    └── deployment.md               # openGauss 数据库部署、授权、SSH 隧道与排错手册
```

---

## 快速开始

### 前置条件

- Go 1.25+
- 可访问的 openGauss 数据库（已准备 `lab1` 模式下的基础表、视图、改分存储过程与审计触发器，详见 [doc/deployment.md](doc/deployment.md)）

### 1. 配置环境变量并运行

以 Windows PowerShell 为例（如通过 SSH 隧道映射到本地 `15432` 端口）：

```powershell
$env:COURSE_DSN = 'host=127.0.0.1 port=15432 dbname=course_lab3 user=jhw sslmode=require connect_timeout=5'
$secret = Read-Host '请输入数据库密码' -AsSecureString
$env:PGPASSWORD = [Net.NetworkCredential]::new('', $secret).Password

go run ./cmd/web
```

启动后浏览器访问：**http://127.0.0.1:8080/**

### 2. 编译单文件可执行程序

```powershell
go build -o course-web.exe ./cmd/web
```

---

## 运行测试

### 离线单元测试（无需连接数据库）

```powershell
$env:COURSE_TEST_DSN = $null
go test ./... -count=1
```

### openGauss 集成测试（需已连接测试库，测试结束自动回滚）

```powershell
$env:COURSE_TEST_DSN = $env:COURSE_DSN
go test ./internal/store/opengauss -run '^TestGradeAuditOnOpenGauss$' -count=1 -v
```
