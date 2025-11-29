# 基于Django房屋租赁系统

**本人可代做毕业设计、课程设计，获取源码，微信号：YCK2050**

### 1、技术栈

| 技术                     | 版本来源                 | 推断版本   |
| ------------------------ | ------------------------ | ---------- |
| Python                   | pycache 显示 cpython-310 | 3.10       |
| Django                   | 文件结构 & 默认 app 格式 | Django 4.2 |
| SQLite                   | 默认 db.sqlite3          | SQLite 3   |
| Bootstrap                |                          | 5.2        |
| Django 内置 ORM          | models 文件中使用        | ——         |
| Django Templating Engine | templates 文件夹         | ——         |
| Django Form / ModelForm  | 注册、登录、帖子表单     | ——         |
| Django Admin             | 存在 admin.py            | ——         |
| Django StaticFiles       | static/                  | ——         |

**前端技术栈**

| 技术        | 推断依据             | 版本                  |
| ----------- | -------------------- | --------------------- |
| Bootstrap   | html 中 class 结构   | Bootstrap 4/5（偏 5） |
| jQuery      | 存在 jQuery 脚本引用 | 3.6                   |
| FontAwesome | 图标 class           | ——                    |

**其他技术**

| 功能     | 技术                         |
| -------- | ---------------------------- |
| 评论系统 | Django + 自定义 templatetags |
| 富文本   | textarea + Django 表单       |
| 文件上传 | Django FileField             |
| 分页功能 | Django Paginator             |

### 2、功能实现（按模块分析）

#### **① House（房源系统）**

- 房源发布
- 房源详情页
- 房源图片上传
- 房源搜索过滤
- 收藏功能/浏览功能
- 房源分类与类型管理

#### **② Forum（论坛系统）**

- 发帖功能 （form.py 中有 PostForm）
- 回帖 / 评论
- 帖子分类
- 阅读量统计
- 帖子排序（最新 / 最热）

#### **③ Common Comment（自定义评论系统）**

- 自定义 `templatetags` → 可挂载到任意模型的通用评论
- 支持评论 / 回复
- 分页加载
- 复用性强（可给文章、房源、帖子通用）

#### **④ Article（文章系统 / 新闻模块）**

- 文章发布 / 编辑
- 文章分类
- 文章详情
- 文章评论（复用 common_comment）

#### **⑤ 用户系统（Accounts）**

- 用户注册 （可能含邮箱或手机号验证）
- 用户登录 / 登出
- 用户资料编辑
- 用户头像上传
- 权限验证（Django Auth）

#### **⑥ 后台管理（Django Admin）**

- 房源管理
- 用户管理
- 评论管理
- 文章管理
- 论坛管理

### 3、创新点

#### ① 独立设计了通用评论系统（common_comment App）

- 可复用于不同模型（文章 / 房源 / 帖子）
- 使用自定义 `templatetags` 进行模板调用
- 提供独立 URL / Views / Models

这是一个高级设计，有扩展性强、不与业务耦合的优点。

####  ② 多模块解耦（article / house / forum 独立）

每个功能模块作为独立 App，结构清晰，符合 Django 最佳实践。

####  ③ 多图片上传 + 文件管理

房源图片上传、论坛封面图等逻辑清晰，结构良好。

####  ④ 房源系统与论坛系统的结合

- 房源发布
- 房源评论
- 论坛讨论
- 用户系统贯通整个站点

这个设计更像一个“小社区网站”，增强产品功能价值。

####  ⑤ 使用 Django 的分页、查询优化

某些列表页使用分页、排序优化，提升性能与体验。 

#### ⑥ 前端用户体验（UX）分析

- UI 简洁，布局清晰：Bootstrap 架构让页面结构规范，易读性强。

- 表单验证比较完善：Django form + 前端提示较完整。

- 移动端支持较好（Bootstrap 响应式）

- 交互体验较自然

  - 点赞/收藏/评论等功能布局合理

  - 列表页 + 详情页结构清晰

### 4、功能展示

#### 网站首页

![screencapture-127-0-0-1-8000-2025-11-29-10_41_11](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-2025-11-29-10_41_11.png)

#### 全部房屋

![screencapture-127-0-0-1-8000-all-property-list-2025-11-29-10_54_20](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-all-property-list-2025-11-29-10_54_20.png)

#### 小区列表

![screencapture-127-0-0-1-8000-communities-2025-11-29-10_55_32](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-communities-2025-11-29-10_55_32.png)

#### 房屋详情页面

![screencapture-127-0-0-1-8000-property-7-2025-11-29-10_58_52](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-property-7-2025-11-29-10_58_52.png)

#### 发布房屋

![image-20251129110022848](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110022848.png)

#### 我收藏的房屋

![image-20251129110050583](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110050583.png)

#### 申请居住列表

![image-20251129110127790](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110127790.png)

#### 房屋租赁信息

![image-20251129110156774](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110156774.png)





#### 资讯页面

![screencapture-127-0-0-1-8000-article-2025-11-29-10_56_25](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-article-2025-11-29-10_56_25.png)

#### 资讯数据可视化

![screencapture-127-0-0-1-8000-article-chart-view-2025-11-29-10_57_29](https://raw.githubusercontent.com/rongdisun/learn/main/img/screencapture-127-0-0-1-8000-article-chart-view-2025-11-29-10_57_29.png)

#### 个人信息

![image-20251129110240372](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110240372.png)

#### 密码修改

![image-20251129110310628](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110310628.png)

#### 后台管理

![image-20251129110334660](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110334660.png)

### 源码获取

![image-20251129110501133](https://raw.githubusercontent.com/rongdisun/learn/main/img/image-20251129110501133.png)