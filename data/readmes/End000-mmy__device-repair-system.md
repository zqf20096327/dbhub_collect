# 政企设备报修与台账管理平台

## 项目简介
面向政企及校园内部设备资产管理场景，基于 Spring Boot + MyBatis 开发的后端系统。实现设备台账 CRUD、分页查询、报修事务流转、Redis 缓存加速，以及基于 DeepSeek 大模型的自然语言查询。项目已完成从 MySQL 到达梦 DM8 的信创适配。

## 技术栈
- Spring Boot 4.x + Spring MVC
- MyBatis 4.0 + XML 动态 SQL
- 达梦数据库 DM8（MySQL 迁移适配）
- Redis（Cache-Aside 旁路缓存）
- PageHelper（达梦分页方言）
- Knife4j（OpenAPI 接口文档）
- DeepSeek API（自然语言转 JSON 查询条件）
- Maven、JSR-303 参数校验、全局异常处理

## 核心亮点
1. 标准三层架构：Controller / Service / Mapper，构造器注入依赖。
2. 统一返回 `Result<T>` + 全局异常 `@RestControllerAdvice` + `@Validated` 参数校验。
3. Redis 旁路缓存：先查缓存，未命中查库并回写 30 分钟过期；增删改后删缓存保证一致性；自定义 JSON 序列化并开启多态类型支持。
4. 报修事务：插入报修单 + 更新设备状态，使用 `@Transactional` 保证原子性。
5. 信创适配：`AUTO_INCREMENT` 改 `IDENTITY(1,1)`、安装达梦 JDBC 驱动、切换数据源、配置 `pagehelper.helper-dialect=dm`。
6. AI 智能查询：调用 DeepSeek API，通过 Prompt 输出 JSON 条件，再用 MyBatis 动态 SQL 查询，避免模型直出 SQL。
7. 集成 Knife4j，访问 `/doc.html` 在线调试。

## 快速启动
1. 启动达梦 DM8 与 Redis。
2. 修改 `src/main/resources/application.properties` 中的数据库密码、Redis 配置和 DeepSeek Key。
3. 运行 `DeviceRepairApplication`。
4. 打开 `http://localhost:8080/doc.html`。

## 作者
- GitHub：https://github.com/End000-mmy
