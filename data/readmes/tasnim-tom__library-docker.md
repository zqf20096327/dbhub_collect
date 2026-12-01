# 图书馆管理系统（Flask + openGauss + Docker）

数据库系统原理2026 实验报告1 项目源码。

## 运行方法
1. 安装 Docker 和 Docker Compose
2. 在项目目录执行：docker compose up -d
3. 浏览器访问：http://虚拟机IP:8080

## 文件说明
- app/：Flask 应用代码（main.py、dao.py）
- db/：数据库初始化脚本
- docker-compose.yml、Dockerfile、requirements.txt：Docker 部署文件
- create_db_tables.sql、load_data.sql：建表和数据脚本
- run_exp*.sh、exp*.sql：课后实验脚本
- jdbc/：JDBC 连接测试程序

小组成员：朱丹（U202460052）、阿拉丁（U202460055）
