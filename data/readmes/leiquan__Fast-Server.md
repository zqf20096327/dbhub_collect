## Fast Server

### A fast running, fast developing Node.js server solution, based on KOA

一个运行速度快、开发速度快的 Node.js 服务端解决方案，基于 KOA

#### 一、运行启动

前提1：安装 Node.js 20.12 或更新版本

前提2：修改env中的服务器地址，使用你自己的

前提3：开发时运行 `cp .env.example .env.development`，部署时运行 `cp .env.example .env.production`，分别填写对应环境的连接参数和凭据。为每个环境单独生成并配置 `SESSION_SECRET`，可用 `openssl rand -hex 32` 生成。只有启用部署 Webhook 时才需要填写 `WEBHOOK_TOKEN`。部署平台注入的同名环境变量优先于文件；如果全部由平台注入，可以省略 `.env.production`。

    npm install     （安装依赖包）

    npm start       （读取 .env.development）

    npm run pm2     （默认读取 .env.production）

直接运行 `node app.js` 时也默认读取 `.env.production`。要用其他文件，可以运行 `ENV_FILE=.env.staging node app.js`。相对文件名以项目根目录为准。

    npm test                  （无需启动服务）
    npm run test:integration   （服务启动后检查 API，可用 API_BASE_URL 指定地址）


#### 二、主要功能及规范：

    每个model自带数据库11基本种操作（增、删、改、查页、查全、模糊查[借助list或者all，参考router/book/search]、求和、计数、自增、一带多），支持事务

    文件上传

    循环定时任务、计划定时事件

    接口权限认证

    redis 缓存 session

    短信验证码发放（需要调整代码，调用短信服务）

    webhook 自动上线

    单元测试

    事件订阅


#### 三、项目背景：

* 通用业务高度重复

        在开发一个常规服务器业务的时候，绝大部分接口，都是在进行数据库的增删改查、联表查询、模糊搜索等操作，这是一个非常重复劳动

        开发中，我们对数据库的操作，分为两类：单表操作和多表操作。针对这两类常见业务，我们对其进行了封装和规范，提高其复用程度

* 开发人员习惯不同

        一千个工程师，有一千种开发风格，很多时候，这些风格并没有好坏之分，只有喜好与否。统一其开发习惯，是一件提高效率的事情，每个人的想法不一样，最简单的想法最容易被接受和理解

* 项目架构不合理，难以扩展

        小型项目中，扩展性的问题不必考虑太多，但是一旦项目到了一定的规模，就会非常的麻烦。比如，公用业务的调用问题比如，用户的授权问题比如，接口数量巨大导致的项目结构问题...等等，这些问题都需要一种可扩展的、稳定、简单的方式去解决

针对以上这些问题，组织了这样的一个解决方案，Fast Server：

* 复用

        高度复用关键代码，节省大量人力，并且提高其可靠性

* 简单

        以文件和文件夹这种最基本、简单的方式来组织代码，避免层层封装，直观、简单、易定位问题，以最低成本迁就工程师的习惯，5分钟成为API开发高手

* 预定义规范

        针对常见的功能，考虑项目本身变的大而复杂的可能，做了非常合理的预定义配置：从项目结构，到功能设置...在此约定下，可以保证可持续开发，合理的预定义规范，可以保证代码的持久健壮性


#### 四、代码结构：精简到了极致，其他的全部干掉了

    -- config 配置文件
        -- auth 需要认证的接口列表
        -- env 环境变量，及其配置
        -- enums 全局变量统一的枚举值
        -- sequelize MySQL 相关的配置
        -- session Redis 相关的session配置

    -- dao 数据操作方法，自带有基本方法，可自定义方法，请参考 dao/book
        --__common.js 为公共dao提供统一的入口，会被所有的dao引用，在router可直接使用

    -- lib，各种库文件代码

    -- models 数据模型，将自动会同步到数据库

    -- router 路由地址，所有的 api 操作
        --__view 专门为MVC模式提供的router文件夹，若没有view此文件夹为空

    -- service，若有，抽象出来的公共业务代码，注意：lib 提供业务无关方法，而 service 则针对具体业务

    -- test  单元测试文件夹， 所有的测试用例
        -- manual 若有，存放手动测试代码，不会跑单元测试

    -- utils 插件和库
        -- event，事件处理器所在文件夹，任何地方通知了，都在此响应
        -- midware，自定义的 KOA 中间件，请注意开发格式
        -- schedule，循环任务和计划任务处理文件夹

    -- views 如果是后端 MVC 架构代码渲染模板，view应该放在此处

#### 五、技术框架：

    后端框架：KOA

    数据模型：Sequelize

    Session选型：koa-redis + koa-generic-session

#### 六、开发步骤：

以新增 `POST /category/list` 为例：

1. 复制 `models/author.js` 到 `models/category.js`，换成分类需要的字段。
2. 复制 `dao/author.js` 到 `dao/category.js`，把引用的模型改成 `../models/category`。
3. 复制 `router/author/list.js` 到 `router/category/list.js`，把 DAO 引用改成 `../../dao/category`。
4. 在 `router/routes.js` 中加一行 `'/category/list': './category/list',`。需要登录的接口在自己的处理器中写 `router.post('/', requireLogin, handler)`，参考 `router/book/update.js`。

DAO 的主模型统一叫 `model`，路由的主 DAO 统一叫 `dao`。复制时只需要换导入路径；同一个文件里用到第二个模型时，再用 `authorModel` 这样的名字区分。

路由可以从 `ctx.state.input` 直接取 `query`、`body`、`page` 和 `pageSize`。列表接口通常只需写一行 `const { body, page, pageSize } = ctx.state.input;`，默认页码和每页条数由通用 DAO 处理。

启动服务后，发送 `POST /category/list?page=1&pageSize=10`。请求体传 `{}` 可分页浏览，返回的 `data.count` 是总数，`data.rows` 是当前页记录。

新增、更新和删除分别参考 `router/book/add.js`、`router/book/update.js` 和 `router/book/delete.js`。更新接口从请求体挑选可写字段，更新和删除接口都从查询参数取 `id`。复制写入接口时，按业务在处理器中明确可写字段、目标记录和访问权限。

#### 七、DAO 详解：

    -- 1. 5个基本方法，增、删、改、查：add、delete、update、list（查页）、all（查全）

    -- 2. 求和、计数和自增分别用 sum、count、increment；模糊搜索参考 router/book/search.js

    -- 3. 一对多关联查表方法，一对多：list_include（复数），此处请参考dao 代码： author/list_include_books

    -- 4.事务请参照dao/book/sale_an_author_book

    -- 5. 其他自定义方法，按照实际需求在每一个 model 对应的 dao中自由定制

#### 八、试调接口

服务启动后，可以用这条命令查看第一页书籍：

```bash
curl -X POST 'http://localhost:3000/book/list?page=1&pageSize=10' \
  -H 'Content-Type: application/json' \
  -d '{}'
```

#### 九、设计思路：

    -- 1.所有的数据结构都应该在 model 里面定义，这个文件夹的存在就是完全为了数据结构而生，不应该有其他任何操作，这在多种框架内都有提供，不赘述

    -- 2.所有的数据操作均应该在 dao 里面：可以在这个文件里放任何复杂的、基本方法不满足的数据操作方法，在外层的 router 直接调用同一个方法即可，这对于保证数据一致性非常有用。另一个场景，sequelize 的方法无法完成查询，必须依赖非常复杂的原始 SQL 语句，那么也可以封装在 dao 里面

    -- 3.任何可以共用的业务逻辑，应该放在 service 里面，本项目展示的主要是数据操作，但是很多项目会有各种上下游依赖等业务需求，凡是公用的业务方法，都应该被封装，然后保持 router 的简洁性

    -- 4.对任何权限操作、数据处理，均应该与 router 分离，也就是：在 utils 里面提供公用的数据、权限处理方法供 router 调用，或者在统一的中间件里面做授权处理，减少router的代码量

    -- 5.所有的延时方法均应该使用异步，异步是 node 的灵魂，必要的时候可以使用 child_prosess

    -- 6.定时、任务应该统一管理，都应该放在 utils/crontab 里面

    -- 7.与业务无关的公共方法，应该放在 lib 里面

    -- 8.中间件应该采用标准的 KOA 格式，放在 utils/midware 里面

#### 十、主要优点：
    --1.核心代码复制粘贴化
    --2.参数操作、数据库操作 Json 化：
    这是对比PHP和Java的重要优势，因为 Json（JavaScript Object Notation） 是JS原生支持的，并且JS支持对象展开操作，...运算符，可以将参数简化，直接省去了一次次的无聊的参数接受、返回的重写
    --3.联表查询傻瓜化
    --4.常见业务标准化

#### 十一、主要问题：
    --1.常规业务有覆盖，但是可能缺失特定功能，比如对PDF的操作，后续要加上
    --2.作为自用快速Starter，大家如果使用过程中遇到了问题，欢迎拍砖和交流
    

#### 十二、扩展优化

    --1.所有的session应该保存在Redis，服务器上除了代码，不应该放任何文件：上传文件、文件session、日志等，应该放在OSS，这样才能够便于扩展集群能力，使用nginx的负载均衡

    --2.socket.io扩容的时候，请注意，因为socket虽然不产生文件，没有文件同步问题，但是，他必须绑定IP，因此有IP问题，请参考： https://www.cnblogs.com/zzsdream/p/8403786.html
