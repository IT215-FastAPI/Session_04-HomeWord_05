import random
import string

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator

app = FastAPI()

students = []

class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    phone: str
    course: str
    note: str | None = Field(default=None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        if not value.strip():
            raise ValueError("full_name không được để trống")
        return value.strip()

    @field_validator("age")
    @classmethod
    def validate_age(cls, value):
        if value < 15 or value > 60:
            raise ValueError("age phải nằm trong khoảng từ 15 đến 60")
        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not value.isdigit():
            raise ValueError("phone chỉ được chứa chữ số")
        if len(value) < 10 or len(value) > 11:
            raise ValueError("phone phải có độ dài từ 10 đến 11 số")
        return value


def generate_registration_code() -> str:
    random_part = "".join(random.choices(string.digits, k=6))
    return f"HV{random_part}"


@app.post("/students/register")
def register_student(student: StudentRegister):
    student_data = student.model_dump()

    # Chuẩn hóa dữ liệu trước khi trả về
    student_data["full_name"] = student_data["full_name"].strip()
    if student_data["note"]:
        student_data["note"] = student_data["note"].strip().lower()

    # Tự tạo mã đăng ký học viên
    registration_code = generate_registration_code()
    student_data["registration_code"] = registration_code

    students.append(student_data)

    return {
        "message": "Đăng ký học viên thành công",
        "data": student_data
    }
