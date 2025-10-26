"""
Custom error handlers for the Employee Events Dashboard
"""
from functools import wraps
from typing import Callable, Any
from report.logging_config import logger

class DashboardError(Exception):
    """Base exception for dashboard errors"""
    pass

class DataValidationError(DashboardError):
    """Raised when data validation fails"""
    pass

class DatabaseError(DashboardError):
    """Raised when database operations fail"""
    pass

class ModelError(DashboardError):
    """Raised when model predictions fail"""
    pass

def handle_errors(func: Callable) -> Callable:
    """
    Decorator to handle errors in dashboard functions

    Args:
        func: Function to wrap

    Returns:
        Wrapped function with error handling
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except DataValidationError as e:
            logger.error(f"Data validation error in {func.__name__}: {str(e)}")
            raise
        except DatabaseError as e:
            logger.error(f"Database error in {func.__name__}: {str(e)}")
            raise
        except ModelError as e:
            logger.error(f"Model error in {func.__name__}: {str(e)}")
            raise
        except Exception as e:
            logger.exception(f"Unexpected error in {func.__name__}: {str(e)}")
            raise DashboardError(f"An unexpected error occurred: {str(e)}") from e

    return wrapper

def log_execution(func: Callable) -> Callable:
    """
    Decorator to log function execution

    Args:
        func: Function to wrap

    Returns:
        Wrapped function with execution logging
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        logger.debug(f"Executing {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Completed {func.__name__}")
        return result

    return wrapper
