
import sqlite3

DATABASE_URL = "site/./test.db"

def setup_database():
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    # Create courses table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_title TEXT NOT NULL
        )
    """)

    # Create lectures table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lectures (
            lecture_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            lecture_no INTEGER,
            lecture_title TEXT NOT NULL,
            lecture_description TEXT,
            FOREIGN KEY (course_id) REFERENCES courses (course_id)
        )
    """)

    # Insert sample courses
    cursor.execute("INSERT INTO courses (course_title) VALUES (?)", ("Introduction to Programming",))
    cursor.execute("INSERT INTO courses (course_title) VALUES (?)", ("Web Development Basics",))
    cursor.execute("INSERT INTO courses (course_title) VALUES (?)", ("Database Management",))
    
    # Get course IDs to link lectures
    cursor.execute("SELECT course_id FROM courses WHERE course_title = ?", ("Introduction to Programming",))
    intro_prog_id = cursor.fetchone()[0]

    cursor.execute("SELECT course_id FROM courses WHERE course_title = ?", ("Web Development Basics",))
    web_dev_id = cursor.fetchone()[0]

    cursor.execute("SELECT course_id FROM courses WHERE course_title = ?", ("Database Management",))
    db_mgmt_id = cursor.fetchone()[0]

    # Insert sample lectures
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (intro_prog_id, 1, "Variables and Data Types", "Understanding fundamental data types and variable declaration.")
    )
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (intro_prog_id, 2, "Control Flow", "Learning about conditional statements and loops.")
    )
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (web_dev_id, 1, "HTML Essentials", "Structuring web content with HTML.")
    )
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (web_dev_id, 2, "CSS Styling", "Styling web pages with CSS and an introduction to Tailwind CSS.")
    )
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (db_mgmt_id, 1, "SQL Basics", "Introduction to SQL queries for data retrieval and manipulation.")
    )
    cursor.execute(
        "INSERT INTO lectures (course_id, lecture_no, lecture_title, lecture_description) VALUES (?, ?, ?, ?)",
        (db_mgmt_id, 2, "Database Design", "Principles of relational database design and normalization.")
    )

    conn.commit()
    conn.close()
    print("Database 'test.db' created and populated with sample data.")

if __name__ == "__main__":
    setup_database()
