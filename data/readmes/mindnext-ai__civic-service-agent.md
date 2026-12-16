# 智政云枢 · 基层智慧政务平台（openGauss + FastAPI + Agnes AI）

面向镇/村两级的基层智慧政务平台：档案管理、费用账单、党建就业、通知待办、文件管理、智能检索、AI 政务助手、数据看板/大屏。

## 分支与合并全景

![分支与合并全景](https://graph.mindnext.cn/graph/mindnext-ai/civic-service-agent.svg)

## 技术栈
- **前端**：Vue 3 + Element Plus + Pinia + Nginx（`intelligent-agricultule-master/zzys_frontend`）
- **后端**：Python FastAPI + SQLAlchemy（`zzys-migration-package/backend`）
- **数据库**：openGauss 5.0（PG 兼容；华为 GaussDB 同源）
- **智能体**：FastAPI + 在线大模型（Agnes AI `agnes-3.0-flash`，OpenAI 兼容）
- **部署**：Docker Compose（openGauss / backend / agent / frontend）

## 目录结构
```
.
├── intelligent-agricultule-master/   # 原项目（前端 Vue3 + 原 Java 后端 + 原 agent，供对照）
├── zzys-migration-package/          # 迁移后交付包（当前线上实现）
│   ├── backend/                     # FastAPI 后端（app/routers、models、scripts）
│   ├── agent-api/                   # 智能 Agent（DeepSeek/Agnes OpenAI 兼容）
│   ├── db/                          # 建库/种子/初始化/索引/质量体检脚本
│   ├── ops/                         # 健康检查、备份、性能测试
│   ├── deploy/                      # Nginx HTTPS 模板
│   ├── docker-compose.yml
│   └── DEPLOY_OPS.md                # 部署运维手册
├── 系统使用教程-管理员版 / 普通用户版 / 系统使用教程
├── 验收演示脚本.md / 验收演示截图/
├── opengauss-fastapi-落地清单.md
└── ship-gate-report.md              # 上线门禁审计
```

## 快速开始
```bash
cd zzys-migration-package
cp .env.example .env        # 填写 GS_PASSWORD / DATABASE_URL / JWT_SECRET / DEEPSEEK_*（Agnes Key）
docker compose up -d opengauss
APP_PASSWORD='<同 DATABASE_URL 口令>' OG_CONTAINER=zzys-opengauss bash db/init.sh
docker compose up -d        # backend :8080 / agent :8000 / frontend :80
```
访问：`http://localhost/`。默认管理员 `admin`，口令在部署/初始化时设置（勿提交 `.env`）。

## 常用脚本
```bash
bash ops/healthcheck.sh     # 健康检查 + 指标
GS_PASSWORD=*** bash ops/backup.sh   # 备份（gs_dump plain SQL + uploads）
bash db/audit_data_quality.sh        # 数据质量体检
bash ops/perf_test.sh                # 性能基线
```

## 接口与监控
- 健康：`/api/health`、`/api/ready`、`/api/live`
- 指标（Prometheus 文本）：`/api/metrics`
- Agent 健康：`:8000/health/`

## 安全
- `.env`、数据库卷、备份、日志均不纳入版本库；
- 生产请更换数据库口令/JWT 密钥/AI Key，启用 HTTPS（`deploy/nginx-https.conf.example`），限制 CORS 白名单并接入监控告警。

## 文档
- [系统使用教程（管理员版）](系统使用教程-管理员版.md)
- [系统使用教程（普通用户版）](系统使用教程-普通用户版.md)
- [验收演示脚本](验收演示脚本.md)
- [落地清单](opengauss-fastapi-落地清单.md)
- [上线门禁报告](ship-gate-report.md)
- 部署运维：[zzys-migration-package/DEPLOY_OPS.md](zzys-migration-package/DEPLOY_OPS.md)

> 原项目采用 MIT 许可证。
