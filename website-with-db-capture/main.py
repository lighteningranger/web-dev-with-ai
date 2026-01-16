from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Configure CORS
origins = [
    "http://localhost",
    "http://localhost:8000", # Assuming the frontend might be served directly or via a simple server
    "http://127.0.0.1",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Lecture(BaseModel):
    number: int
    description: str

class Course(BaseModel):
    title: str
    description: str
    lectures: List[Lecture]

@app.get("/courses", response_model=List[Course])
async def get_courses():
    # In a real application, this data would come from a database
    courses_data = [
        {
            "title": "Introduction to Web Development",
            "description": "Learn the basics of web development, including HTML, CSS, and JavaScript.",
            "lectures": [
                {"number": 1, "description": "Introduction to HTML"},
                {"number": 2, "description": "Styling with CSS"},
                {"number": 3, "description": "JavaScript Fundamentals"},
                {"number": 4, "description": "Responsive Design Principles"},
                {"number": 5, "description": "Introduction to DOM Manipulation"},
            ],
        },
        {
            "title": "Python for Data Science",
            "description": "An introduction to Python programming for data analysis and machine learning.",
            "lectures": [
                {"number": 1, "description": "Python Basics and Data Types"},
                {"number": 2, "description": "Numpy for Numerical Operations"},
                {"number": 3, "description": "Pandas for Data Manipulation"},
                {"number": 4, "description": "Data Visualization with Matplotlib and Seaborn"},
                {"number": 5, "description": "Introduction to Machine Learning with Scikit-learn"},
            ],
        },
        {
            "title": "Database Management Systems",
            "description": "Understand the concepts of database design, SQL, and database administration.",
            "lectures": [
                {"number": 1, "description": "Introduction to Databases and SQL"},
                {"number": 2, "description": "Relational Database Design"},
                {"number": 3, "description": "Advanced SQL Queries"},
                {"number": 4, "description": "Database Normalization"},
                {"number": 5, "description": "NoSQL Databases Overview"},
            ],
        },
    ]
    return courses_data
