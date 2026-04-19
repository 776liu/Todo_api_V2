  
# Todo List API

## 技术架构
- **Web 框架**: FastAPI
- **数据验证**: Pydantic 模型
- **ORM**: SQLAlchemy
- **数据库**: MySQL
- **测试框架**: pytest + pytest-cov
- **测试客户端**: Starlette TestClient

# 
        (4.15新增)
    - 实现数据持久层 - 使用 MySQL 数据库进行存储，完成了基本的CRUD 功能
        (4.19新增)
    - 单元测试 - 完整的 CRUD 操作测试
    - 错误处理测试 - 404、422 等异常情况验证
    - 边界条件测试 - 不存在资源的访问测
    - 代码覆盖率 - 97%+ 覆盖率报告
    - 测试隔离 - 使用事务回滚保证测试独立性 


##  已完成功能：
- **创建** (POST `/todos/`) - 创建新的待办事项
- **查询全部** (GET `/todos/`) - 支持关键词搜索、状态筛选、分页
- **查询单个** (GET `/todos/{id}`) - 根据 ID 获取待办事项
- **更新** (PUT `/todos/{id}`) - 更新待办事项信息
- **删除** (DELETE `/todos/{id}`) - 删除待办事项
- **数据持久化** - 使用 MySQL 数据库存储