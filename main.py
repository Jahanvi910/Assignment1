from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def greet():
    return {
        "message" : "Welcome to my first API assignment"
    }

@app.get('/about')
def about():
    return {
        "student_name": "Jahanvi",
        "course": "FastAPI",
        "topic": "First API Assignment",
        "status": "Learning"
    }


@app.get('/trainer')
def trainer():
    return {
        "name": "Hemmant",
        "role": "trainer",
        "subject" : "FastAPI"
    }

@app.get('/students')
def students():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 week"

        }
    ]

@app.get('/students/{student_id}')

def get_student_by_id(student_id : int):
    return{
        "student_id": student_id,
        "message" : "Learning Dynamic URL's"
    }
    

@app.get('/courses/{course_id}')
def get_course_by_id(course_id : int):
    return{
        "course_id" : course_id,
        "message" : "Learning Dynamic URL's,now for courses"
    }

from fastapi import FastAPI

app = FastAPI()

@app.get("/books/{book_id}/author/{author_id}")
def get_book_author(book_id: int, author_id: int):
    return {
        "book_id": book_id,
        "author_id": author_id
    }


@app.get("/students/{student_id}/courses/{course_name}")
def get_student_course(student_id: int, course_name: str):
    return {
        "student_id": student_id,
        "course_name": course_name
    }


