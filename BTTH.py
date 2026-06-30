from fastapi import FastAPI
from typing import Optional

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(mode: Optional[str] = None, category: Optional[str] = None):
    filtered_data = courses

    if mode:
        filtered_data = [c for c in filtered_data if c["mode"].lower() == mode.lower()]

    if category:
        filtered_data = [c for c in filtered_data if c["category"].lower() == category.lower()]

    return {
        "message": f"Tìm thấy {len(filtered_data)} khóa học phù hợp",
        "data": filtered_data
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    course = next((c for c in courses if c["id"] == course_id), None)

    if course:
        return {
            "message": "Tìm thấy khóa học",
            "data": course
        }
    
    return {
        "message": "Không tìm thấy khóa học"
    }
