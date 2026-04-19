import logging
import os
from logging.handlers import RotatingFileHandler

from fastapi import Request,Response
import time
import uuid


def setup_logger():
    # 目录
    os.makedirs("logs", exist_ok=True)
    # 记录器
    logger = logging.getLogger("todo_api")
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件处理器(10mb,5份)
    file_handler = RotatingFileHandler("logs/todo_api.log",
                                      maxBytes=10 * 1024 * 1024,
                                      backupCount=5,
                                      encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def add_request_logging(app):
    # 日志记录器
    logger = logging.getLogger("todo_api")
    
    @app.middleware("http")
    async def log_request(request: Request, call_next):
        # +trace_id
        trace_id = request.headers.get("X-Trace-ID", str(uuid.uuid4()))
        request.state.trace_id = trace_id

        # 响应开始
        start_time = time.time()
        logger.info(f"->ID:{trace_id} - {request.method} {request.url.path}")

        try:
            response = await call_next(request)
            # 响应耗时
            process_time = (time.time() - start_time) * 1000
            # 响应结束
            logger.info(f"<-ID:{trace_id} - {request.method} {request.url.path}"
                        f" - Status:{response.status_code} - Time:{process_time:.2f}ms")
            response.headers["X-Trace-ID"] = trace_id
            return response
        except Exception as e:
            logger.error(f"请求处理异常: {e}", exc_info=True)
            raise


