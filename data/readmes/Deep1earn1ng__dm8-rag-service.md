# dm8-rag-service

内网离线环境下的知识库问答服务骨架，数据库用达梦 DM8。

> 个人练习项目。目的是搞清楚两件事：内网离线部署时依赖怎么准备、国产数据库适配要注意什么。

## 为什么单独做这个

客户现场通常不能连外网，模型和依赖都得提前打包；数据库也不是 MySQL，而是达梦 DM8。这两点会让很多“本地能跑”的项目直接失效。

## 目录

```
app/
  main.py          FastAPI 入口
  db.py            达梦连接与 DAO
  retriever.py     本地向量检索
  config.py        配置（数据库、模型路径）
docs/
  dm8-notes.md     达梦踩坑记录
sql/
  schema.sql       建表脚本
requirements.txt
```

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| POST | /documents | 上传文档并入库 |
| GET | /documents | 文档列表 |
| POST | /qa | 提问，返回答案与引用 |
| GET | /health | 健康检查 |

## 本地跑起来

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 待完成

- [ ] 达梦建表与连接测试
- [ ] 文档切分（按段落 + 重叠）
- [ ] 本地 embedding（bge-small-zh）
- [ ] 向量检索（先暴力检索，再考虑 FAISS）
- [ ] 生成层（本地 Ollama 或 mock 返回）
- [ ] 引用来源回填
