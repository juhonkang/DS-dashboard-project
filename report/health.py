"""
Health check utilities for the Employee Events Dashboard
"""
import sqlite3
from pathlib import Path
from typing import Dict, Any
from datetime import datetime
from report.config import Config
from report.logging_config import logger

class HealthChecker:
    """Performs health checks on application components"""

    @staticmethod
    def check_database() -> Dict[str, Any]:
        """
        Check database connectivity

        Returns:
            Dictionary with database health status
        """
        try:
            db_path = Config.get_db_path()
            if not db_path.exists():
                return {
                    "status": "unhealthy",
                    "message": f"Database file not found: {db_path}"
                }

            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            conn.close()

            return {
                "status": "healthy",
                "message": "Database connection successful"
            }
        except Exception as e:
            logger.error(f"Database health check failed: {e}")
            return {
                "status": "unhealthy",
                "message": f"Database error: {str(e)}"
            }

    @staticmethod
    def check_model() -> Dict[str, Any]:
        """
        Check machine learning model availability

        Returns:
            Dictionary with model health status
        """
        try:
            model_path = Config.get_model_path()
            if not model_path.exists():
                return {
                    "status": "unhealthy",
                    "message": f"Model file not found: {model_path}"
                }

            # Try to load model
            from report.utils import load_model
            model = load_model()

            if model is None:
                return {
                    "status": "unhealthy",
                    "message": "Model failed to load"
                }

            return {
                "status": "healthy",
                "message": "Model loaded successfully"
            }
        except Exception as e:
            logger.error(f"Model health check failed: {e}")
            return {
                "status": "unhealthy",
                "message": f"Model error: {str(e)}"
            }

    @staticmethod
    def check_cache() -> Dict[str, Any]:
        """
        Check cache system

        Returns:
            Dictionary with cache health status
        """
        try:
            from report.cache import cache_manager

            if Config.CACHE_ENABLED:
                test_key = "__health_check__"
                test_value = "test"
                cache_manager.save_to_cache(test_key, test_value)
                result = cache_manager.get_from_cache(test_key)

                if result == test_value:
                    return {
                        "status": "healthy",
                        "message": "Cache system operational"
                    }
                else:
                    return {
                        "status": "degraded",
                        "message": "Cache test failed"
                    }
            else:
                return {
                    "status": "disabled",
                    "message": "Cache is disabled"
                }
        except Exception as e:
            logger.error(f"Cache health check failed: {e}")
            return {
                "status": "unhealthy",
                "message": f"Cache error: {str(e)}"
            }

    @staticmethod
    def get_system_info() -> Dict[str, Any]:
        """
        Get system information

        Returns:
            Dictionary with system information
        """
        return {
            "version": "1.0.0",
            "environment": Config.APP_ENV,
            "timestamp": datetime.now().isoformat(),
            "host": Config.APP_HOST,
            "port": Config.APP_PORT
        }

    @classmethod
    def perform_health_check(cls) -> Dict[str, Any]:
        """
        Perform comprehensive health check

        Returns:
            Dictionary with complete health status
        """
        database_health = cls.check_database()
        model_health = cls.check_model()
        cache_health = cls.check_cache()
        system_info = cls.get_system_info()

        # Determine overall status
        components = [database_health, model_health, cache_health]
        if all(c["status"] == "healthy" or c["status"] == "disabled" for c in components):
            overall_status = "healthy"
        elif any(c["status"] == "unhealthy" for c in components):
            overall_status = "unhealthy"
        else:
            overall_status = "degraded"

        return {
            "status": overall_status,
            "system": system_info,
            "components": {
                "database": database_health,
                "model": model_health,
                "cache": cache_health
            }
        }
