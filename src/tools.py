from langchain.tools import tool
from src.models.student import Student
from src.extensions import db

@tool(description="use this tool to add a new student to the database. Provide name, email, department, and age.")
def create_student(name: str, email: str, department: str, age: int) -> str:
    """create a new student in the database with the provided information.
    args:
        name(str): The name of the student.
        email(str): The email of the student.
        department(str): The department of the student.
        age(int): The age of the student."""
    errors = []

    if name is not None and not name.strip():
        errors.append("Name is required.")

    if email is None or not email.strip():
        errors.append("Email is required.")

    if department is None or not department.strip():
        errors.append("Department is required.")

    if age is None:
        errors.append("Age must be an integer.")

    if errors:
        return "Error: " + "; ".join(errors)



    new_student = Student(name=name, email=email, department=department, age=age)
    db.session.add(new_student)
    db.session.commit()
    return f"Student {name} added successfully with email {email}."

@tool(description="use this tool to get number of students in the database.")
def get_student_count() -> str:
    count = Student.query.count()
    return f"There are {count} students in the database."

@tool(description="use this tool to update a student's information by ID.")
def update_student(student_id: int, name: str = None, email: str = None, department: str = None,  age: int = None) -> str:
    student = Student.query.get(student_id)
    if not student:
        return f"Student with ID {student_id} not found."

    if name is not None:
        student.name = name
    if email is not None:
        student.email = email
    if department is not None:
        student.department = department
    if age is not None:
        student.age = age

    db.session.commit()
    return f"Student with ID {student_id} updated successfully."

@tool(description="use this tool to get student by id.")
def get_student_by_id(student_id: int) -> str:
    student = Student.query.get(student_id)
    if not student:
        return f"Student with ID {student_id} not found."
    return f"Student ID: {student.id}, Name: {student.name}, Email: {student.email}, Department: {student.department}, Age: {student.age}"

@tool(description="use this tool to get students by email.")
def get_student_by_email(email: str) -> str:
    student = Student.query.filter_by(email=email).first()
    if not student:
        return f"Student with email {email} not found."
    return f"Student ID: {student.id}, Name: {student.name}, Email: {student.email}, Department: {student.department}, Age: {student.age}"

@tool(description="use this tool to delete a student from the database.")
def delete_student(student_id: int) -> str:
    student = Student.query.get(student_id)
    if not student:
        return f"Student with ID {student_id} not found."
    db.session.delete(student)
    db.session.commit()
    return f"Student with ID {student_id} deleted successfully."

@tool(description="A list of all available student management tools.")
def list_of_tools() -> list:
    return [
        "create_student",
        "get_student_count",
        "update_student",
        "get_student_by_id",
        "get_student_by_email",
        "delete_student"
    ]

list_of_tools = [create_student, get_student_count, update_student, get_student_by_id, get_student_by_email, delete_student]