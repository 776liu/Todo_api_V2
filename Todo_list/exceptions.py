from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import logging

logger = logging.getLogger("todo_api")


def register_exception_handlers(app):
    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        trace_id = getattr(request.state, "trace_id", "unknown")
        logger.error(f"ID:{trace_id} - HTTP异常: {exc.status_code} - {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.detail, "trace_id": trace_id}
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        trace_id = getattr(request.state, "trace_id", "unknown")
        logger.error(f"ID:{trace_id} - 参数验证失败: {exc.errors()}")
        return JSONResponse(
            status_code=422,
            content={"error": "参数验证失败", "details": exc.errors(), "trace_id": trace_id}
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        trace_id = getattr(request.state, "trace_id", "unknown")
        logger.error(f"ID:{trace_id} - 未处理异常: {str(exc)}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"error": "服务器内部错误", "trace_id": trace_id}
        )