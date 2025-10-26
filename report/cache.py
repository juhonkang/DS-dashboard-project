"""
Caching utilities for the Employee Events Dashboard
"""
from functools import wraps, lru_cache
from typing import Callable, Any, Optional
from datetime import datetime, timedelta
import hashlib
import pickle
from pathlib import Path
from report.logging_config import logger

class CacheManager:
    """Manages caching for dashboard data"""

    def __init__(self, cache_dir: Optional[Path] = None, ttl_minutes: int = 60):
        """
        Initialize cache manager

        Args:
            cache_dir: Directory for cache files
            ttl_minutes: Time-to-live for cache entries in minutes
        """
        self.cache_dir = cache_dir or Path(__file__).parent.parent / 'cache'
        self.cache_dir.mkdir(exist_ok=True)
        self.ttl = timedelta(minutes=ttl_minutes)
        self._memory_cache = {}

    def _get_cache_key(self, func_name: str, *args, **kwargs) -> str:
        """
        Generate cache key from function name and arguments

        Args:
            func_name: Name of the function
            *args: Positional arguments
            **kwargs: Keyword arguments

        Returns:
            Cache key string
        """
        key_data = f"{func_name}:{str(args)}:{str(sorted(kwargs.items()))}"
        return hashlib.md5(key_data.encode()).hexdigest()

    def _is_cache_valid(self, cache_file: Path) -> bool:
        """
        Check if cache file is still valid

        Args:
            cache_file: Path to cache file

        Returns:
            True if cache is valid, False otherwise
        """
        if not cache_file.exists():
            return False

        file_time = datetime.fromtimestamp(cache_file.stat().st_mtime)
        return datetime.now() - file_time < self.ttl

    def get_from_cache(self, key: str) -> Optional[Any]:
        """
        Retrieve data from cache

        Args:
            key: Cache key

        Returns:
            Cached data or None if not found/expired
        """
        # Check memory cache first
        if key in self._memory_cache:
            data, timestamp = self._memory_cache[key]
            if datetime.now() - timestamp < self.ttl:
                logger.debug(f"Cache hit (memory): {key}")
                return data
            else:
                del self._memory_cache[key]

        # Check file cache
        cache_file = self.cache_dir / f"{key}.pkl"
        if self._is_cache_valid(cache_file):
            try:
                with open(cache_file, 'rb') as f:
                    data = pickle.load(f)
                    logger.debug(f"Cache hit (file): {key}")
                    # Store in memory cache for faster access
                    self._memory_cache[key] = (data, datetime.now())
                    return data
            except Exception as e:
                logger.error(f"Error loading cache file {key}: {e}")
                cache_file.unlink(missing_ok=True)

        logger.debug(f"Cache miss: {key}")
        return None

    def save_to_cache(self, key: str, data: Any) -> None:
        """
        Save data to cache

        Args:
            key: Cache key
            data: Data to cache
        """
        # Save to memory cache
        self._memory_cache[key] = (data, datetime.now())

        # Save to file cache
        cache_file = self.cache_dir / f"{key}.pkl"
        try:
            with open(cache_file, 'wb') as f:
                pickle.dump(data, f)
            logger.debug(f"Saved to cache: {key}")
        except Exception as e:
            logger.error(f"Error saving to cache {key}: {e}")

    def clear_cache(self) -> None:
        """Clear all cache entries"""
        self._memory_cache.clear()
        for cache_file in self.cache_dir.glob('*.pkl'):
            cache_file.unlink()
        logger.info("Cache cleared")

# Global cache manager instance
cache_manager = CacheManager()

def cached(ttl_minutes: int = 60):
    """
    Decorator to cache function results

    Args:
        ttl_minutes: Time-to-live for cache in minutes

    Returns:
        Decorated function
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            cache_key = cache_manager._get_cache_key(func.__name__, *args, **kwargs)

            # Try to get from cache
            result = cache_manager.get_from_cache(cache_key)
            if result is not None:
                return result

            # Execute function and cache result
            result = func(*args, **kwargs)
            cache_manager.save_to_cache(cache_key, result)
            return result

        return wrapper
    return decorator

# Memory-only cache for frequently accessed small data
@lru_cache(maxsize=128)
def memory_cached_wrapper(func_name: str, *args):
    """LRU cache wrapper for small, frequently accessed data"""
    pass
