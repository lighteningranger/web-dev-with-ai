import sqlite3

def create_and_populate_database(db_name='university_courses.db'):
    """
    Creates a SQLite database for university courses and lectures,
    defines the schema, and populates it with sample data.
    """
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        # 1. Create Tables
        # Courses Table: Stores information about each course.
        # course_id: Primary key, auto-incrementing integer.
        # course_title: Name of the course, must be unique.
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Courses (
                course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_title TEXT NOT NULL UNIQUE
            );
        ''')

        # Lectures Table: Stores information about each lecture.
        # lecture_id: Primary key, auto-incrementing integer.
        # course_id: Foreign key linking to the Courses table.
        # lecture_no: Sequential number of the lecture within a course.
        # lecture_title: Title of the lecture.
        # description: Detailed description of the lecture content.
        # UNIQUE (course_id, lecture_no): Ensures that lecture numbers are unique for each course.
        # ON DELETE CASCADE: If a course is deleted, all its associated lectures are also deleted.
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Lectures (
                lecture_id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_id INTEGER NOT NULL,
                lecture_no INTEGER NOT NULL,
                lecture_title TEXT NOT NULL,
                description TEXT,
                FOREIGN KEY (course_id) REFERENCES Courses(course_id) ON DELETE CASCADE,
                UNIQUE (course_id, lecture_no)
            );
        ''')
        conn.commit()
        print("Tables 'Courses' and 'Lectures' created successfully.")

        # 2. Populate Sample Data
        # Insert sample courses. 'INSERT OR IGNORE' prevents errors if courses already exist.
        cursor.execute("INSERT OR IGNORE INTO Courses (course_title) VALUES (?)", ('Database Systems',))
        cursor.execute("INSERT OR IGNORE INTO Courses (course_title) VALUES (?)", ('Web Development Fundamentals',))
        conn.commit()

        # Retrieve course_ids to link lectures correctly
        cursor.execute("SELECT course_id FROM Courses WHERE course_title = 'Database Systems'")
        db_systems_course_id = cursor.fetchone()[0]

        cursor.execute("SELECT course_id FROM Courses WHERE course_title = 'Web Development Fundamentals'")
        web_dev_course_id = cursor.fetchone()[0]

        # Insert sample lectures for 'Database Systems'
        lectures_db_systems = [
            (db_systems_course_id, 1, 'Introduction to Databases', 'Overview of database concepts and types.'),
            (db_systems_course_id, 2, 'Relational Model', 'Understanding tables, rows, and columns.'),
            (db_systems_course_id, 3, 'SQL Basics', 'SELECT, INSERT, UPDATE, DELETE statements.')
        ]
        cursor.executemany("INSERT OR IGNORE INTO Lectures (course_id, lecture_no, lecture_title, description) VALUES (?, ?, ?, ?)", lectures_db_systems)

        # Insert sample lectures for 'Web Development Fundamentals'
        lectures_web_dev = [
            (web_dev_course_id, 1, 'HTML Structure', 'Basic HTML tags and document structure.'),
            (web_dev_course_id, 2, 'CSS Styling', 'Applying styles to web pages.'),
            (web_dev_course_id, 3, 'JavaScript Introduction', 'Client-side scripting basics.')
        ]
        cursor.executemany("INSERT OR IGNORE INTO Lectures (course_id, lecture_no, lecture_title, description) VALUES (?, ?, ?, ?)", lectures_web_dev)
        conn.commit()
        print("Sample data populated successfully.")

    except sqlite3.Error as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    create_and_populate_database()
    print("\nDatabase 'university_courses.db' created and populated.")

    # Optional: Verify data by printing contents
    print("\n--- Verifying Data ---")
    conn = None
    try:
        conn = sqlite3.connect('university_courses.db')
        cursor = conn.cursor()

        print("\nCourses:")
        cursor.execute("SELECT course_id, course_title FROM Courses")
        for row in cursor.fetchall():
            print(f"  ID: {row[0]}, Title: {row[1]}")

        print("\nLectures:")
        cursor.execute("""
            SELECT C.course_title, L.lecture_no, L.lecture_title, L.description
            FROM Lectures L
            JOIN Courses C ON L.course_id = C.course_id
            ORDER BY C.course_title, L.lecture_no
        """)
        for row in cursor.fetchall():
            print(f"  Course: {row[0]}, Lecture No: {row[1]}, Title: {row[2]}, Description: {row[3]}")

    except sqlite3.Error as e:
        print(f"Error during data verification: {e}")
    finally:
        if conn:
            conn.close()
