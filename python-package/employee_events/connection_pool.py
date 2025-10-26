"""
Database connection pooling for employee_events package
"""
import sqlite3
from typing import Optional
from contextlib import contextmanager
from queue import Queue, Empty
import threading
from pathlib import Path

class ConnectionPool:
    """
    Thread-safe SQLite connection pool

    This pool manages a set of database connections to improve performance
    and resource utilization when handling multiple concurrent requests.
    """

    def __init__(self, database_path: str, pool_size: int = 5):
        """
        Initialize connection pool

        Args:
            database_path: Path to SQLite database file
            pool_size: Maximum number of connections in the pool
        """
        self.database_path = database_path
        self.pool_size = pool_size
        self._pool = Queue(maxsize=pool_size)
        self._lock = threading.Lock()
        self._total_connections = 0

        # Pre-populate pool with connections
        for _ in range(pool_size):
            self._pool.put(self._create_connection())

    def _create_connection(self) -> sqlite3.Connection:
        """
        Create a new database connection

        Returns:
            SQLite connection object
        """
        conn = sqlite3.connect(self.database_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        self._total_connections += 1
        return conn

    def get_connection(self, timeout: float = 5.0) -> sqlite3.Connection:
        """
        Get a connection from the pool

        Args:
            timeout: Maximum time to wait for a connection (seconds)

        Returns:
            SQLite connection object

        Raises:
            Empty: If no connection is available within timeout
        """
        try:
            return self._pool.get(timeout=timeout)
        except Empty:
            # Pool is exhausted, create a new connection if under limit
            with self._lock:
                if self._total_connections < self.pool_size * 2:
                    return self._create_connection()
                else:
                    raise RuntimeError("Connection pool exhausted")

    def return_connection(self, conn: sqlite3.Connection) -> None:
        """
        Return a connection to the pool

        Args:
            conn: SQLite connection to return
        """
        try:
            # Rollback any uncommitted transactions
            conn.rollback()
            self._pool.put_nowait(conn)
        except Exception:
            # Pool is full, close the connection
            conn.close()
            with self._lock:
                self._total_connections -= 1

    @contextmanager
    def get_cursor(self):
        """
        Context manager for getting a database cursor

        Yields:
            SQLite cursor object

        Example:
            with pool.get_cursor() as cursor:
                cursor.execute("SELECT * FROM table")
                results = cursor.fetchall()
        """
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            yield cursor
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            self.return_connection(conn)

    def close_all(self) -> None:
        """Close all connections in the pool"""
        while not self._pool.empty():
            try:
                conn = self._pool.get_nowait()
                conn.close()
            except Empty:
                break

        with self._lock:
            self._total_connections = 0

    def __del__(self):
        """Cleanup when pool is destroyed"""
        self.close_all()

# Global connection pool instance
_pool: Optional[ConnectionPool] = None
_pool_lock = threading.Lock()

def get_pool(database_path: Optional[str] = None, pool_size: int = 5) -> ConnectionPool:
    """
    Get or create the global connection pool

    Args:
        database_path: Path to database file (required for first call)
        pool_size: Size of the connection pool

    Returns:
        ConnectionPool instance
    """
    global _pool

    if _pool is None:
        with _pool_lock:
            if _pool is None:
                if database_path is None:
                    raise ValueError("database_path required for pool initialization")
                _pool = ConnectionPool(database_path, pool_size)

    return _pool

def close_pool() -> None:
    """Close the global connection pool"""
    global _pool

    if _pool is not None:
        with _pool_lock:
            if _pool is not None:
                _pool.close_all()
                _pool = None
