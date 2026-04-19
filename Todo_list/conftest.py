import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from Todo_list.db_models import Base
from Todo_list.main import app
from Todo_list.routers.todos import get_db

# 测试专用数据库环境（独立数据库）
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:qqqqqqql@127.0.0.1:3306/todo_test_db?charset=utf8mb4"
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # 手动控制事务执行



@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.rollback()
        db.close()


@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    # 使用测试版本的
    app.dependency_overrides[get_db] = override_get_db
    from fastapi.testclient import TestClient
    # 创建测试客户端
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
