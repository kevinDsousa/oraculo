from fastapi import Request
from fastapi.responses import JSONResponse
from .exceptions import InvalidUsageError, ToolExecutionError

def setup_exception_handlers(app):
    """_summary_

    Args:
        app (_type_): _description_
    """
    @app.exception_handler(InvalidUsageError)
    async def invalid_usage_exception_handler(request: Request, exc: InvalidUsageError):
        return JSONResponse(
            status_code=400,
            content={"detail": exc.detail},
        )

    @app.exception_handler(ToolExecutionError)
    async def tool_execution_exception_handler(request: Request, exc: ToolExecutionError):
        return JSONResponse(
            status_code=500,
            content={"detail": exc.detail},
        )
