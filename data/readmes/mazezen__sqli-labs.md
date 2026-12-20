# SQL Injection Labs
> SQL注入练习附带实操靶场. 
> 
* 靶场由 PHP5 + MariaDB + Apache2 构建, 运行在 Docker 中.
* 以关卡的形式了解SQL注入,一边玩一边学习. 尝试自己通过每一个关卡, 如果进行不下去. 
可以查看 《MySQL注入天书》查看通关教程， 电子版图书位于仓库 book目录下。
* 实操记录: `exercise.md`
* 仓库代码来自于: https://github.com/Audi-1/sqli-labs


## 安装

```bash
git clone https://github.com/mazezen/sqli-labs
cd sqli-labs
docker-compose up --build -d
```
访问: http://127.0.0.1:1337/, 先执行 Setup/reset Database for labs

![](./images/index.png)
> 数据库密码: 123456
![](./images/mariadb.png)

## 资源
- https://github.com/Audi-1/sqli-labs
- https://dummy2dummies.blogspot.com/

## 免责声明
出于教育目的，此应用程序故意易受攻击。严禁在生产服务器上部署此应用程序。
