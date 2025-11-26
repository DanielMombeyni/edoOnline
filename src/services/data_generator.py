from abc import ABC, abstractmethod
from typing import List, Dict, Any
from faker import Faker
import random
from datetime import datetime, timedelta

from src.models.base import EntityFactory
from src.core.database import DatabaseManager, PostgresConnection


class IDataGenerator(ABC):
    """Interface for data generators"""

    @abstractmethod
    def generate(self, count: int) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def save_to_database(self, data: List[Dict[str, Any]]):
        pass


class BaseDataGenerator(IDataGenerator):
    """Base generator with common functionality"""

    def __init__(self):
        self.fake = Faker()
        self.db_manager = DatabaseManager(PostgresConnection())

    def generate(self, count: int) -> List[Dict[str, Any]]:
        raise NotImplementedError

    def save_to_database(self, data: List[Dict[str, Any]]):
        raise NotImplementedError


class StudentGenerator(BaseDataGenerator):
    """Student-specific data generator"""

    def generate(self, count: int) -> List[Dict[str, Any]]:
        students = []
        for _ in range(count):
            student = {
                "first_name": self.fake.first_name(),
                "last_name": self.fake.last_name(),
                "email": self.fake.unique.email(),
                "phone": self.fake.phone_number()[:20],
                "city": self.fake.city(),
                "registration_date": self.fake.date_time_this_year(),
                "status": random.choice(["active", "inactive", "suspended"]),
            }
            students.append(student)
        return students

    def save_to_database(self, data: List[Dict[str, Any]]):
        query = """
            INSERT INTO students (first_name, last_name, email, phone, city, registration_date, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        with self.db_manager as db:
            for student in data:
                params = (
                    student["first_name"],
                    student["last_name"],
                    student["email"],
                    student["phone"],
                    student["city"],
                    student["registration_date"],
                    student["status"],
                )
                db.execute(query, params)


class CourseGenerator(BaseDataGenerator):
    """Course-specific data generator"""

    def __init__(self, instructor_ids: List[int]):
        super().__init__()
        self.instructor_ids = instructor_ids

    def generate(self, count: int) -> List[Dict[str, Any]]:
        courses = []
        course_templates = [
            ("Python Programming", "Learn Python programming", "Programming", 99.99),
            ("Data Science", "Data analysis and visualization", "Data Science", 149.99),
            ("Web Development", "Full-stack web development", "Web Dev", 129.99),
            ("Machine Learning", "ML algorithms and applications", "AI/ML", 199.99),
        ]

        for _ in range(count):
            title, description, category, price = random.choice(course_templates)
            course = {
                "title": f"{title} {random.randint(1, 100)}",
                "description": description,
                "instructor_id": random.choice(self.instructor_ids),
                "price": price + random.randint(-20, 20),
                "duration_hours": random.randint(10, 60),
                "category": category,
                "created_date": self.fake.date_time_this_year(),
                "is_active": random.choice([True, False]),
            }
            courses.append(course)
        return courses

    def save_to_database(self, data: List[Dict[str, Any]]):
        query = """
            INSERT INTO courses (title, description, instructor_id, price, duration_hours, category, created_date, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        with self.db_manager as db:
            for course in data:
                params = (
                    course["title"],
                    course["description"],
                    course["instructor_id"],
                    course["price"],
                    course["duration_hours"],
                    course["category"],
                    course["created_date"],
                    course["is_active"],
                )
                db.execute(query, params)


class DataGenerationService:
    """Orchestrator for data generation (Facade Pattern)"""

    def __init__(self):
        self.generators = {}

    def register_generator(self, name: str, generator: IDataGenerator):
        self.generators[name] = generator

    def generate_and_save(self, generator_name: str, count: int):
        if generator_name not in self.generators:
            raise ValueError(f"Unknown generator: {generator_name}")

        generator = self.generators[generator_name]
        data = generator.generate(count)
        generator.save_to_database(data)
        return len(data)
