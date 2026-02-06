from flask import Flask, jsonify, request, send_from_directory
from flask_sqlalchemy import SQLAlchemy
import re
import os

app = Flask(__name__, static_folder='static', static_url_path='')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)

@app.route('/')
def home():
    return send_from_directory('static', 'index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('query', '').lower()

        if 'add' in user_message and 'student' in user_message:
            # Try multiple patterns for name
            name_match = re.search(r'(?:named?|name|with name)\s+([^,]+)', user_message) or re.search(r'student\s+([^,]+)', user_message)
            # Try multiple patterns for email
            email_match = re.search(r'email[:\s]+([^,\s]+)', user_message)
            # Try multiple patterns for department
            dept_match = re.search(r'department\s+(?:is\s+)?([^,\s]+)', user_message)
            # Try multiple patterns for age
            age_match = re.search(r'age\s+(?:is\s+)?(\d+)', user_message)
            
            if name_match and email_match and dept_match and age_match:
                name = name_match.group(1).strip()
                email = email_match.group(1).strip()
                department = dept_match.group(1).strip()
                age = int(age_match.group(1))
                
                student = Student(name=name, email=email, department=department, age=age)
                db.session.add(student)
                db.session.commit()
                return jsonify({'response': f'Student {name} added successfully with email {email}.'})
            else:
                return jsonify({'response': f'Missing information. Found: name={name_match.group(1) if name_match else "None"}, email={email_match.group(1) if email_match else "None"}, dept={dept_match.group(1) if dept_match else "None"}, age={age_match.group(1) if age_match else "None"}'})
        
        elif 'count' in user_message or 'how many' in user_message:
            count = Student.query.count()
            return jsonify({'response': f'There are {count} students in the database.'})
        
        elif 'find' in user_message and 'email' in user_message:
            email_match = re.search(r'email ([^\s]+)', user_message)
            if email_match:
                email = email_match.group(1).strip()
                student = Student.query.filter_by(email=email).first()
                if student:
                    return jsonify({'response': f'Student ID: {student.id}, Name: {student.name}, Email: {student.email}, Department: {student.department}, Age: {student.age}'})
                else:
                    return jsonify({'response': f'Student with email {email} not found.'})
        
        elif 'add' in user_message or 'new' in user_message:
            return jsonify({'response': 'To add a student, please provide: name, email, department, and age. Example: "Add a student named John Doe with email john@email.com, department Computer Science, age 20"'})
        
        return jsonify({'response': 'I can help you add students, count students, or find students by email. Please try one of the example commands.'})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)