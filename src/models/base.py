from abc import ABC
from typing import Dict, Any, List
from datetime import datetime
import uuid


class BaseModel(ABC):
    """Base class for all data models"""

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def to_dict(self) -> Dict[str, Any]:
        """Convert model to dictionary"""
        return {k: v for k, v in self.__dict__.items() if not k.startswith("_")}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Create model from dictionary"""
        return cls(**data)


class EntityFactory:
    """Factory pattern for creating entities"""

    @staticmethod
    def create_entity(entity_type: str, **kwargs) -> BaseModel:
        entity_class = EntityRegistry.get_entity(entity_type)
        return entity_class(**kwargs)


class EntityRegistry:
    """Registry for entity classes (avoids circular imports)"""

    _entities = {}

    @classmethod
    def register(cls, entity_type: str, entity_class):
        cls._entities[entity_type] = entity_class

    @classmethod
    def get_entity(cls, entity_type: str):
        if entity_type not in cls._entities:
            raise ValueError(f"Unknown entity type: {entity_type}")
        return cls._entities[entity_type]
