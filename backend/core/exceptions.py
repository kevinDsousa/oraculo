# Custom exception classes for the application

class InvalidUsageError(Exception):
    """Raised when the user provides invalid input (e.g., bad format)."""
    def __init__(self, detail: str):
        self.detail = detail

class ToolExecutionError(Exception):
    """Raised when an external tool or process fails."""
    def __init__(self, detail: str):
        self.detail = detail
