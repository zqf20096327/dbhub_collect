# 瓶瓶有账

高校实验室危化品台账。当前版本是 Git 标签 `demo-v2`。可以登录，管理员维护组织，安全员维护目录、导入化学品、查看柜子平面图并入库，成员提交和撤销领用申请，负责人审批并填写意见，首页列出过期、低库存、开封过久和在库余量。领用达到批准量后申请变为已领完。管理员和安全员可以看审计日志、导出预警、查看管制品月报。

## 启动

需要 Windows、Python 3.11 或更高版本、Docker Desktop。先打开 Docker Desktop，再在本目录执行：

```powershell
powershell -File scripts\bootstrap.ps1
powershell -File scripts\start_web.ps1
```

第一条准备数据库，第二条安装依赖并启动网站。网站启动时以 `chem_owner` 执行 `db/migrations`，库里还没有用户时导入 `db/seeds`。再启动一次不会重复执行。

演示账号 `admin`、`wang`、`zhang`、`li`、`zhao`、`chen` 的口令都是 `Demo@2026`。打开 http://127.0.0.1:8080 会进入登录页。页面路径和角色见 `docs/04-接口约定.md`。数据库口令在 `.env`，示例见 `.env.example`。

已经合入的扩展：邹俞涵的目录详情、CAS 查重、柜子平面图、批量导入和说明书链接；谢子康的审批意见、撤销、超期标记、领完判定、审计、余量统计、预警导出和管制品月报。当时的分工留在 `docs/协作说明.md`。

## 停止

在运行网站的窗口按 Ctrl+C。数据库容器继续留着，下次只执行 `scripts\start_web.ps1`。

在本目录停止数据库容器：

```powershell
docker compose stop
```

连同演示数据一起删除，下次启动会重新迁移并导入种子：

```powershell
docker compose down -v
```
