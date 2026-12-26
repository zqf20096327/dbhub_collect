# Vulinbox 靶场源码（MySQL 版 + 达梦 DM8 版）

基于 [yaklang/yaklang](https://github.com/yaklang/yaklang) commit `fefb2a6fb15232c75cc4438a63cd7c9338672701` 的 `common/vulinbox` SQL 注入靶场，将原 SQLite 存储层改为 **MySQL 5.7** 与 **达梦 DM8** 两套实现。本仓库只存放改造后的 Go 源文件。

> ⚠️ 以下口令均为**本机靶场测试口令**，仅用于本地学习与测试，请勿用于生产环境。

## 数据库账号与密码

| 版本 | 数据库 | 用户名 | 密码 | 连接地址 |
|---|---|---|---|---|
| MySQL 版 | `vulinbox` | `root` | **`root`** | `127.0.0.1:3306` |
| 达梦版（管理员） | `DAMENG` | `SYSDBA` | **`Dameng123`** | `127.0.0.1:5236` |
| 达梦版（靶场 schema） | `VULINBOX` | `VULINBOX` | **`Dameng123`** | `127.0.0.1:5236?schema=VULINBOX` |

- MySQL 的 `root/123456` 会被拒绝（ERROR 1045），有效密码为 `root`。
- 达梦 `SYSAUDITOR` 密码同为 `Dameng123`，开发版授权到期日 `2027-11-03`。
- 可用环境变量覆盖连接串：`VULINBOX_MYSQL_DSN`、`VULINBOX_DM_DSN`。

连接示例：

```cmd
D:\phpstudy_pro\Extensions\MySQL5.7.26\bin\mysql.exe -h 127.0.0.1 -u root -proot -D vulinbox
D:\dmdbms\bin\disql.exe SYSDBA/Dameng123@127.0.0.1:5236
D:\dmdbms\bin\disql.exe VULINBOX/Dameng123@127.0.0.1:5236
```

## 目录结构

```text
├── README.md
├── mysql/                       # MySQL 版：覆盖到 yaklang 源码根目录
│   └── common/
│       ├── consts/vulinbox.go
│       ├── consts/database.go
│       └── vulinbox/db.go
└── dameng/                      # 达梦 DM8 版：覆盖到 yaklang 源码根目录
    └── common/
        ├── consts/vulinbox.go
        ├── consts/database.go
        └── vulinbox/db.go
```

## 编译步骤

1. 获取 yaklang 指定 commit 的源码：

```cmd
git clone https://github.com/yaklang/yaklang.git
cd yaklang
git checkout fefb2a6fb15232c75cc4438a63cd7c9338672701
```

2. 准备数据库：

```sql
-- MySQL
CREATE DATABASE IF NOT EXISTS vulinbox DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

-- 达梦 DM8
CREATE USER VULINBOX IDENTIFIED BY Dameng123;
GRANT DBA TO VULINBOX;
```

3. 把 `mysql/` 或 `dameng/` 下的 3 个 Go 文件按相对路径覆盖到 yaklang 源码对应位置，然后编译：

```cmd
:: MySQL 版
go build -p 2 -o vulinbox-mysql.exe ./common/vulinboxrunner

:: 达梦版（必须带 dameng tag 启用原生 DM 驱动）
go build -tags dameng -p 2 -o vulinbox-dm.exe ./common/vulinboxrunner
```

4. 启动（监听 `0.0.0.0`）：

```cmd
vulinbox-mysql.exe --nohttps --host 0.0.0.0 --port 8083
vulinbox-dm.exe    --nohttps --host 0.0.0.0 --port 8081
```

首次启动会自动建表并写入初始数据：`vulin_users` 26 行、`vulin_visitors` 5 行、`sessions` 1 行、`user_orders` 5 行、`user_carts` 4 行，两个版本一致。

## 改造点

1. `common/consts/vulinbox.go`：`CreateVulinboxDatabase` 由 `SQLiteExtend` 改为 `MySQL` 或 `damenggorm.Dialect`。
2. `common/vulinbox/db.go`：连接本地 MySQL / DM8，兼容 MySQL 返回 `[]byte` 与 DM8 返回 16 字节原始二进制的 `MD5()` 结果。
3. `common/consts/database.go`：禁用 SQLite PRAGMA 钩子（`CGO_ENABLED=0` 且无 gcc 时 `SQLiteConn.Exec/Query` 不可用）。

## 方言差异

靶场部分注入案例含 MySQL 专属语法（`SLEEP()`、`GROUP_CONCAT`、反引号等），在达梦上会按达梦语法报错；标准 `OR 1=1`、`UNION SELECT ... FROM DUAL`、报错注入等 Oracle/达梦系 payload 可正常使用。
