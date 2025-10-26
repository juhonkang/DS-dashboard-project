"""
Unit tests for caching functionality
"""
import pytest
from pathlib import Path
import time
from report.cache import CacheManager, cached

class TestCacheManager:
    """Test suite for CacheManager class"""

    @pytest.fixture
    def cache_manager(self, tmp_path):
        """Create a temporary cache manager for testing"""
        return CacheManager(cache_dir=tmp_path, ttl_minutes=1)

    def test_cache_miss(self, cache_manager):
        """Test cache miss returns None"""
        result = cache_manager.get_from_cache("nonexistent_key")
        assert result is None

    def test_cache_hit(self, cache_manager):
        """Test cache hit returns stored data"""
        test_data = {"key": "value", "number": 42}
        cache_manager.save_to_cache("test_key", test_data)
        result = cache_manager.get_from_cache("test_key")
        assert result == test_data

    def test_cache_expiration(self, cache_manager):
        """Test cache expiration after TTL"""
        # Create cache manager with very short TTL
        short_cache = CacheManager(cache_dir=cache_manager.cache_dir, ttl_minutes=0.01)
        short_cache.save_to_cache("test_key", "test_data")

        # Wait for cache to expire
        time.sleep(1)

        result = short_cache.get_from_cache("test_key")
        assert result is None

    def test_memory_cache(self, cache_manager):
        """Test memory cache functionality"""
        test_data = [1, 2, 3, 4, 5]
        cache_manager.save_to_cache("memory_key", test_data)

        # First retrieval from memory cache
        result1 = cache_manager.get_from_cache("memory_key")
        assert result1 == test_data

        # Second retrieval should also be from memory cache
        result2 = cache_manager.get_from_cache("memory_key")
        assert result2 == test_data

    def test_clear_cache(self, cache_manager):
        """Test clearing all cache"""
        cache_manager.save_to_cache("key1", "value1")
        cache_manager.save_to_cache("key2", "value2")

        cache_manager.clear_cache()

        assert cache_manager.get_from_cache("key1") is None
        assert cache_manager.get_from_cache("key2") is None

    def test_cached_decorator(self):
        """Test cached decorator functionality"""
        call_count = 0

        @cached(ttl_minutes=60)
        def expensive_function(x):
            nonlocal call_count
            call_count += 1
            return x * 2

        # First call should execute function
        result1 = expensive_function(5)
        assert result1 == 10
        assert call_count == 1

        # Second call should use cache
        result2 = expensive_function(5)
        assert result2 == 10
        assert call_count == 1  # Function not called again

        # Different argument should execute function
        result3 = expensive_function(10)
        assert result3 == 20
        assert call_count == 2
