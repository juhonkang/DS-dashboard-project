"""
Unit tests for configuration management
"""
import pytest
from pathlib import Path
from report.config import Config

class TestConfig:
    """Test suite for Config class"""

    def test_config_has_base_dir(self):
        """Test Config has BASE_DIR attribute"""
        assert hasattr(Config, 'BASE_DIR')
        assert isinstance(Config.BASE_DIR, Path)

    def test_config_has_app_settings(self):
        """Test Config has application settings"""
        assert hasattr(Config, 'APP_ENV')
        assert hasattr(Config, 'APP_HOST')
        assert hasattr(Config, 'APP_PORT')
        assert hasattr(Config, 'DEBUG')

    def test_config_has_database_settings(self):
        """Test Config has database settings"""
        assert hasattr(Config, 'DB_PATH')
        assert hasattr(Config, 'DB_FULL_PATH')

    def test_config_has_cache_settings(self):
        """Test Config has cache settings"""
        assert hasattr(Config, 'CACHE_ENABLED')
        assert hasattr(Config, 'CACHE_TTL_MINUTES')
        assert hasattr(Config, 'CACHE_DIR')

    def test_config_has_logging_settings(self):
        """Test Config has logging settings"""
        assert hasattr(Config, 'LOG_LEVEL')
        assert hasattr(Config, 'LOG_DIR')

    def test_config_has_model_settings(self):
        """Test Config has model settings"""
        assert hasattr(Config, 'MODEL_PATH')

    def test_config_default_values(self):
        """Test Config default values"""
        assert Config.APP_HOST == '127.0.0.1'
        assert Config.APP_PORT == 5001
        assert Config.CACHE_ENABLED in [True, False]

    def test_get_db_path(self):
        """Test get_db_path method"""
        db_path = Config.get_db_path()
        assert isinstance(db_path, Path)

    def test_get_model_path(self):
        """Test get_model_path method"""
        model_path = Config.get_model_path()
        assert isinstance(model_path, Path)

    def test_is_development(self):
        """Test is_development method"""
        result = Config.is_development()
        assert isinstance(result, bool)

    def test_is_production(self):
        """Test is_production method"""
        result = Config.is_production()
        assert isinstance(result, bool)
