# Enterprise OA & Approval Workflow Backend (`enterprise-oa-demo`)

基于 **Spring Boot 2.7 + MyBatis + MySQL + JWT** 的企业级 OA 审批与公文流转后端示例项目，主要用于模拟企业真实 Java 业务系统的 **Git 远程代码安全审计（SAST / Joern CPG / Multi-Agent 污点分析 / 增量扫描）** 场景。

## 技术栈

- **框架**：Spring Boot 2.7.14 (Java 11)
- **持久层**：MyBatis 2.3.1 + MySQL 8
- **认证**：JWT (`io.jsonwebtoken:jjwt`) + `HandlerInterceptor`
- **构建工具**：Apache Maven

## 模块结构

```text
src/main/java/com/corp/oa/
├── EnterpriseOaApplication.java
├── common/         # 统一 API 响应封装
├── config/         # 鉴权拦截器、WebMvc 与 RestTemplate 配置
├── security/       # JWT 签发校验与 ThreadLocal 用户上下文
├── model/          # 员工、审批单、查询条件、公文附件实体
├── mapper/         # MyBatis Mapper 接口
├── service/        # 认证、审批工作流、公文处理、Webhook 通知服务
└── controller/     # REST API 控制器
src/main/resources/
├── application.yml
└── mapper/         # MyBatis XML 映射文件
sql/
└── schema.sql      # 数据库建表脚本
```

## 快速构建

```bash
mvn -B clean compile
```

> **声明**：本项目仅用于静态代码安全审计与自动化安全工具（如 DeepAudit）测试，配置文件中的所有凭据均为演示占位数据，切勿直接部署于生产环境。
