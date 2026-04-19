
from fastapi import FastAPI
from Todo_list.logging_config import setup_logger,add_request_logging
from Todo_list.routers.todos import router
import uvicorn
from contextlib import asynccontextmanager
from Todo_list.database import engine
from Todo_list.db_models import Base

logger = setup_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("----->初始化数据库")
    Base.metadata.create_all(bind=engine)
    logger.info("----->启动服务")
    yield
    logger.info("----->关闭服务")

app = FastAPI(
    title="Todo_List API",
    description="一个简单的Todo_List API",
    version="0.1.0",
    lifespan=lifespan,
)

# 请求日志中间件
add_request_logging(app)

# 注册路由 prefix，给所有router路由加上路径前缀
app.include_router(router,prefix="/todos")

if __name__ == '__main__':
    uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)
