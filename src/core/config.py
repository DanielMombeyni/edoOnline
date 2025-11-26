from dataclasses import dataclass
from typing import Dict, Any
import os


@dataclass(frozen=True)
class DatabaseConfig:
    host: str = os.getenv("DB_HOST", "postgres")
    database: str = os.getenv("DB_NAME", "online_education")
    user: str = os.getenv("DB_USER", "admin")
    password: str = os.getenv("DB_PASSWORD", "password")
    port: int = int(os.getenv("DB_PORT", 5432))


@dataclass(frozen=True)
class KafkaConfig:
    bootstrap_servers: str = os.getenv("KAFKA_BROKERS", "kafka:9092")
    group_id: str = os.getenv("KAFKA_GROUP_ID", "education-group")


@dataclass(frozen=True)
class ClickHouseConfig:
    host: str = os.getenv("CLICKHOUSE_HOST", "clickhouse")
    database: str = os.getenv("CLICKHOUSE_DB", "analytics")
    user: str = os.getenv("CLICKHOUSE_USER", "admin")
    password: str = os.getenv("CLICKHOUSE_PASSWORD", "password")
    port: int = int(os.getenv("CLICKHOUSE_PORT", 9000))


class Config:
    """Central configuration manager (Singleton Pattern)"""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.db = DatabaseConfig()
            cls._instance.kafka = KafkaConfig()
            cls._instance.ch = ClickHouseConfig()
        return cls._instance
