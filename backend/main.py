from fastapi import FastAPI
from .api.v1 import tools as tools_v1
from .core.exception_handlers import setup_exception_handlers

app = FastAPI(
    title="Oraculo API",
    description="An Open-Source Intelligence (OSINT) dashboard API.",
    version="0.1.0",
)

# Setup global exception handlers
setup_exception_handlers(app)

# Include routers from different versions/modules
app.include_router(tools_v1.router, prefix="/api/v1/tools", tags=["Tools v1"])

@app.get("/", tags=["General"])
def read_root():
    """Returns the welcome message for the API."""
    return {"message": "Oraculo API is running."}

@app.get("/health", tags=["Monitoring"])
def health_check():
    """Health check endpoint to confirm the API is active."""
    return {"status": "ok"}
