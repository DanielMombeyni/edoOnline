from src.models.base import BaseModel, EntityRegistry
from datetime import datetime


class Student(BaseModel):
    def __init__(self, **kwargs):
        self.student_id = kwargs.get("student_id")
        self.first_name = kwargs.get("first_name")
        self.last_name = kwargs.get("last_name")
        self.email = kwargs.get("email")
        self.phone = kwargs.get("phone")
        self.city = kwargs.get("city")
        self.registration_date = kwargs.get("registration_date", datetime.now())
        self.status = kwargs.get("status", "active")
        super().__init__(**kwargs)


class Course(BaseModel):
    def __init__(self, **kwargs):
        self.course_id = kwargs.get("course_id")
        self.title = kwargs.get("title")
        self.description = kwargs.get("description")
        self.instructor_id = kwargs.get("instructor_id")
        self.price = kwargs.get("price", 0.0)
        self.duration_hours = kwargs.get("duration_hours", 0)
        self.category = kwargs.get("category")
        self.created_date = kwargs.get("created_date", datetime.now())
        self.is_active = kwargs.get("is_active", True)
        super().__init__(**kwargs)


class Enrollment(BaseModel):
    def __init__(self, **kwargs):
        self.enrollment_id = kwargs.get("enrollment_id")
        self.student_id = kwargs.get("student_id")
        self.course_id = kwargs.get("course_id")
        self.enrollment_date = kwargs.get("enrollment_date", datetime.now())
        self.completion_status = kwargs.get("completion_status", "in_progress")
        self.completed_date = kwargs.get("completed_date")
        super().__init__(**kwargs)



EntityRegistry.register("student", Student)
EntityRegistry.register("course", Course)
EntityRegistry.register("enrollment", Enrollment)
