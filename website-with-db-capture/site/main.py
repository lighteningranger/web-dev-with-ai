
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from typing import List
import sqlite3

# Pydantic models for data validation and serialization
class Lecture(BaseModel):
    number: int
    description: str

class Course(BaseModel):
    id: int
    title: str
    description: str # Added description to the Course model based on frontend expectation
    lectures: List[Lecture]

# Database connection
DATABASE_URL = "site/./test.db" # Assuming the database file will be in the site directory

def get_db():
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row  # This allows accessing columns by name
    try:
        yield conn
    finally:
        conn.close()

app = FastAPI()

@app.get("/courses", response_model=List[Course])
async def read_courses(db: sqlite3.Connection = Depends(get_db)):
    cursor = db.cursor()
    
    # Fetch all courses
    cursor.execute("SELECT course_id, course_title FROM courses")
    courses_data = cursor.fetchall()
    
    courses_list = []
    for course_row in courses_data:
        course_id = course_row["course_id"]
        course_title = course_row["course_title"]
        
        # Fetch lectures for each course
        cursor.execute(
            "SELECT lecture_no, lecture_description FROM lectures WHERE course_id = ?",
            (course_id,)
        )
        lectures_data = cursor.fetchall()
        
        lectures_list = [
            Lecture(number=lecture["lecture_no"], description=lecture["lecture_description"])
            for lecture in lectures_data
        ]
        
        # For demonstration purposes, we'll use the course title as a simple description.
        # In a real application, you might have a separate description column for courses.
        courses_list.append(
            Course(
                id=course_id,
                title=course_title,
                description=f"An introductory course on {course_title}.", # Placeholder description
                lectures=lectures_list
            )
        )
    
    return courses_list

