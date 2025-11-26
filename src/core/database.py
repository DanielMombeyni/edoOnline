from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
import psycopg2
from clickhouse_driver import Client as ClickhouseClient
from src.core.config import Config


class DatabaseConnection(ABC):
    """Abstract Base Class for database connections"""

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def execute_query(self, query: str, params: Optional[tuple] = None):
        pass


class PostgresConnection(DatabaseConnection):
    """PostgreSQL implementation"""

    def __init__(self):
        self.config = Config().db
        self._connection = None

    def connect(self):
        if self._connection is None or self._connection.closed:
            self._connection = psycopg2.connect(
                host=self.config.host,
                database=self.config.database,
                user=self.config.user,
                password=self.config.password,
                port=self.config.port,
            )
        return self._connection

    def disconnect(self):
        if self._connection and not self._connection.closed:
            self._connection.close()

    def execute_query(self, query: str, params: Optional[tuple] = None):
        conn = self.connect()
        with conn.cursor() as cursor:
            cursor.execute(query, params or ())
            if query.strip().upper().startswith("SELECT"):
                return cursor.fetchall()
            conn.commit()


class ClickHouseConnection(DatabaseConnection):
    """ClickHouse implementation"""

    def __init__(self):
        self.config = Config().ch
        self._client = None

    def connect(self):
        if self._client is None:
            self._client = ClickhouseClient(
                host=self.config.host,
                database=self.config.database,
                user=self.config.user,
                password=self.config.password,
                port=self.config.port,
            )
        return self._client

    def disconnect(self):
        if self._client:
            self._client.disconnect()

    def execute_query(self, query: str, params: Optional[tuple] = None):
        client = self.connect()
        return client.execute(query, params or ())


class DatabaseManager:
    """Facade pattern for database operations"""

    def __init__(self, connection: DatabaseConnection):
        self.connection = connection

    def __enter__(self):
        self.connection.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.connection.disconnect()

    def execute(self, query: str, params: Optional[tuple] = None):
        return self.connection.execute_query(query, params)
