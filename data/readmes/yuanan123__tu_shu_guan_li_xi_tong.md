# 图书信息管理系统（Java SSM）

一个基于 **SSM（Spring + SpringMVC + MyBatis）** 框架开发的轻量级图书信息管理系统，采用经典的 Java Web 技术栈（JSP + MySQL），实现了图书及图书类别的增删改查、管理员登录鉴权、图书封面图片上传、数据导出 Excel 等功能。结构清晰、易于二次开发，适合作为 SSM 框架学习、课程设计或毕业设计参考项目。

## ✨ 功能特性

### 🔐 系统管理
- 管理员登录 / 注销（基于 Session 的会话管理）
- 在线修改登录密码（旧密码校验 + 二次确认）

### 📚 图书类型管理
- 图书类型的添加 / 删除 / 修改
- 分页查询（每页 10 条）
- 前台列表浏览与详情查看
- 字段：类别名称、可借阅天数

### 📖 图书管理
- 图书的添加 / 删除 / 修改
- 多条件组合查询：书名、图书类型、条形码、出版日期，并支持分页（每页 5 条）
- 图书封面图片上传（UUID 重命名，限制 2MB）
- 前台图书浏览与详情展示
- 查询结果一键导出为 Excel（基于 Apache POI，支持封面图片嵌入）
- 字段：条形码、书名、所属类别、价格、库存、出版社、出版日期、封面图

## 🛠 技术栈

| 分层       | 技术选型                                                       |
| ---------- | -------------------------------------------------------------- |
| 后端框架   | Spring 4.0.0 + SpringMVC 4.0.0 + MyBatis 3.4.1（mybatis-spring 1.3.0） |
| 持久层     | MyBatis（XML 映射）+ Apache DBCP 连接池                        |
| 数据库     | MySQL 5.x                                                      |
| 前端视图   | JSP + JSTL（页面编码 gb2312）+ HTML/CSS/JavaScript             |
| 表单校验   | Hibernate Validator 4.3.0（基于 JSR-303 注解）                 |
| 文件上传   | Commons FileUpload 1.2.1（CommonsMultipartResolver，上限 2MB） |
| Excel 导出 | Apache POI 3.0.2                                               |
| 缓存       | Ehcache 2.6.5（MyBatis 二级缓存）                              |
| 日志       | Log4j 1.2.17 / Log4j 2.3 + SLF4J                               |
| Web 容器   | Tomcat 7/8（Servlet 2.5）                                      |
| 开发工具   | Eclipse（Dynamic Web Project，jar 位于 `WebContent/WEB-INF/lib`） |

## 📂 项目结构

```
图书信息管理系统-java/
├── config/                          # 配置文件
│   ├── jdbc.properties              # 数据库连接配置
│   ├── log4j.properties             # 日志配置
│   ├── mybatis/
│   │   └── sqlMapConfig.xml         # MyBatis 全局配置
│   └── spring/
│       ├── applicationContext-dao.xml        # 数据源 + SqlSessionFactory + Mapper 扫描
│       ├── applicationContext-service.xml    # Service 组件扫描
│       ├── applicationContext-transaction.xml# 声明式事务管理
│       └── springmvc.xml                     # SpringMVC 配置（视图解析/上传/校验/异常）
├── src/com/shuangyulin/
│   ├── controller/                  # 控制层
│   │   ├── BaseController.java      # 通用数据绑定 + 图片上传处理
│   │   ├── BookController.java      # 图书管理
│   │   ├── BookTypeController.java  # 图书类型管理
│   │   └── SystemController.java    # 登录/注销/改密
│   ├── service/                     # 业务层（@Transactional 声明式事务）
│   │   ├── BookService.java
│   │   ├── BookTypeService.java
│   │   └── AdminService.java
│   ├── mapper/                      # 持久层接口 + MyBatis XML 映射
│   │   ├── AdminMapper(.java/.xml)
│   │   ├── BookMapper(.java/.xml)
│   │   └── BookTypeMapper(.java/.xml)
│   ├── po/                          # 持久化对象（实体）
│   │   ├── Admin.java
│   │   ├── Book.java
│   │   └── BookType.java
│   └── utils/
│       ├── ExportExcelUtil.java     # POI 通用 Excel 导出工具
│       └── UserException.java       # 自定义业务异常
├── WebContent/                      # Web 资源（JSP / CSS / 图片 / 上传目录）
│   ├── login.jsp / main.jsp / index.jsp ...
│   ├── Book_*.jsp                   # 图书相关页面（增/改/查/详情）
│   ├── BookType_*.jsp               # 图书类型相关页面
│   ├── css/ images/ upload/
│   └── WEB-INF/
│       ├── web.xml                  # Servlet 容器配置（加载 Spring 配置）
│       └── lib/                     # 全部第三方依赖 jar
└── mysql数据库脚本/
    └── book_db.sql                  # 建库建表 + 初始数据脚本
```

## 🗄 数据库设计

数据库名：`book_db`，共 3 张表：

| 表名         | 说明     | 主要字段                                                                 |
| ------------ | -------- | ------------------------------------------------------------------------ |
| `admin`      | 管理员表 | `username`(主键), `password`                                             |
| `t_booktype` | 图书类别 | `bookTypeId`(主键,自增), `bookTypeName`, `days`(可借天数)                |
| `t_book`     | 图书信息 | `barcode`(主键), `bookName`, `bookType`(外键→t_booktype), `price`, `count`, `publish`, `publishDate`, `photoBook` |

> 初始数据内置 2 个图书类别（计算机类、历史类）和 6 本示例图书，管理员默认账号 `a` / 密码 `a`。

## 🚀 快速开始

### 环境要求
- JDK 1.7 及以上
- Tomcat 7 / 8
- MySQL 5.x
- Eclipse IDE for Java EE Developers（推荐）

### 部署步骤

1. **导入数据库**
   - 创建数据库 `book_db`
   - 使用 Navicat / 命令行导入 `mysql数据库脚本/book_db.sql`

2. **修改数据库连接**
   - 打开 `config/jdbc.properties`，按本地环境修改：
     ```properties
     jdbc.driver=com.mysql.jdbc.Driver
     jdbc.url=jdbc:mysql://127.0.0.1:3306/book_db
     jdbc.username=root
     jdbc.password=你的密码
     ```
   > 默认配置已指向 `book_db`（账号 `root` / 密码 `root`），请按本地 MySQL 实际情况修改用户名与密码。

3. **导入项目**
   - Eclipse → `File → Import → Existing Projects into Workspace`，选择 `图书信息管理系统-java` 目录。

4. **配置运行环境**
   - 将项目部署到 Tomcat（Add and Remove 到对应 Server）。
   - 确认 `WebContent/WEB-INF/lib` 下 jar 已加入构建路径。

5. **启动访问**
   - 启动 Tomcat，浏览器访问：`http://localhost:8080/项目名/`
   - 前台首页可直接浏览图书与图书类型。
   - 点击页面底部「后台登陆」，使用默认账号 **a / a** 登录管理后台。

## 🔗 主要访问路径

| 功能         | 路径                                | 说明                |
| ------------ | ----------------------------------- | ------------------- |
| 前台首页     | `/`                                 | 图书浏览入口        |
| 后台登录     | `/login`                            | GET 渲染 / POST 校验 |
| 注销         | `/logout`                           | 销毁 Session        |
| 修改密码     | `/changePassword`                   | POST                |
| 图书列表     | `/Book/list`                        | 后台分页查询        |
| 图书前台列表 | `/Book/frontlist`                   | 前台浏览            |
| 添加图书     | `/Book/add`                         | GET 渲染 / POST 提交 |
| 修改图书     | `/Book/{barcode}/update`            |                     |
| 图书详情     | `/Book/{barcode}/frontshow`         |                     |
| 删除图书     | `/Book/{barcode}/delete`            |                     |
| 导出 Excel   | `/Book/OutToExcel`                  | 下载 .xls 文件      |
| 类别列表     | `/BookType/list`                    | 后台分页查询        |
| 类别前台列表 | `/BookType/frontlist`               | 前台浏览            |
| 添加/修改/删除类别 | `/BookType/add`、`/BookType/{id}/update`、`/BookType/{id}/delete` | |

## 📌 说明与注意事项

- **编码**：JSP 与 Java 源文件采用 `gb2312/GBK` 编码，在部分 IDE 中可能出现中文乱码，导入时请注意工作区编码设置。
- **构建方式**：项目为传统 Eclipse Dynamic Web Project，未使用 Maven，所有依赖 jar 已置于 `WebContent/WEB-INF/lib`。
- **安全提示**：图书查询条件采用 SQL 字符串拼接方式构建（见 `BookService.queryBook`），仅作学习演示用途，生产环境请改用 MyBatis 参数绑定（`#{}`）以避免 SQL 注入风险；默认管理员密码为弱口令，部署后请及时修改。
- **文件上传**：封面上传单文件限制 2MB，超出会跳转到 `upload_error.jsp`。

## 📜 开源协议

本项目仅供学习交流使用，欢迎参考与二次开发。
