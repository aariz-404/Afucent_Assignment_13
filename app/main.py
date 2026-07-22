from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# -------------------------------
# Question 6
# -------------------------------

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }


# -------------------------------
# Question 7
# -------------------------------

@app.get("/about")
def about():
    return {
        "company": "Afucent Technologies",
        "location": "New Delhi",
        "services": "Software Development & Training"
    }


# -------------------------------
# Question 8
# -------------------------------

@app.get("/contact")
def contact():
    return {
        "email": "intern@afucent.com",
        "phone": "+91-9876543210"
    }


# -------------------------------
# Question 9
# -------------------------------

@app.get("/services")
def services():

    return {
        "services": [
            "Python Development",
            "Web Development",
            "FastAPI Development",
            "Database Management",
            "Cloud Services"
        ]
    }


# -------------------------------
# Question 10
# -------------------------------

students = [

    {
        "id": 1,
        "name": "Rahul",
        "course": "Python"
    },

    {
        "id": 2,
        "name": "Aman",
        "course": "Java"
    },

    {
        "id": 3,
        "name": "Neha",
        "course": "Python"
    },

    {
        "id": 4,
        "name": "Riya",
        "course": "SQL"
    },

    {
        "id": 5,
        "name": "Arjun",
        "course": "Java"
    }

]

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str



@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_student(student: Student):

    students.append(student.dict())

    return {
        "message": "Student Added Successfully",
        "student": student
    }



@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:

        if student["id"] == student_id:
            return student

    return {
        "message": "Student Not Found"
    }

employees = [

    {
        "id":1,
        "name":"Raj",
        "department":"HR"
    },

    {
        "id":2,
        "name":"Amit",
        "department":"IT"
    },

    {
        "id":3,
        "name":"Riya",
        "department":"Marketing"
    }

]


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:

        if employee["id"] == employee_id:
            return employee

    return {
        "message":"Employee Not Found"
    }

products = [

    {
        "id":1,
        "name":"Laptop",
        "category":"Electronics"
    },

    {
        "id":2,
        "name":"Keyboard",
        "category":"Electronics"
    },

    {
        "id":3,
        "name":"Chair",
        "category":"Furniture"
    }

]


@app.get("/products/{product_id}")
def get_product(product_id: int):

    for product in products:

        if product["id"] == product_id:
            return product

    return {
        "message":"Product Not Found"
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):

        if student["id"] == student_id:

            students[index] = updated_student.dict()

            return {
                "message": "Student Updated Successfully",
                "student": updated_student
            }

    return {
        "message": "Student Not Found"
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student Deleted Successfully"
            }

    return {
        "message": "Student Not Found"
    }

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.get("/students")
def filter_students(course: str = None):

    if course is None:
        return students

    result = []

    for student in students:

        if student["course"].lower() == course.lower():
            result.append(student)

    return result

@app.get("/employees")
def filter_employee(department: str = None):

    if department is None:
        return employees

    result=[]

    for employee in employees:

        if employee["department"].lower()==department.lower():
            result.append(employee)

    return result

@app.get("/products")
def filter_product(category: str = None):

    if category is None:
        return products

    result=[]

    for product in products:

        if product["category"].lower()==category.lower():
            result.append(product)

    return result

