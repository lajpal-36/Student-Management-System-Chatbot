from flask import Blueprint, request, jsonify
from src.tools import create_student, get_student_count, get_student_by_email
import re

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('query', '').lower()

        # Simple pattern matching for student operations
        if 'add' in user_message and 'student' in user_message:
            # Extract student info from message
            name_match = re.search(r'named? ([^,]+)', user_message)
            email_match = re.search(r'email ([^,\s]+)', user_message)
            dept_match = re.search(r'department ([^,]+)', user_message)
            age_match = re.search(r'age (\d+)', user_message)
            
            if name_match and email_match and dept_match and age_match:
                name = name_match.group(1).strip()
                email = email_match.group(1).strip()
                department = dept_match.group(1).strip()
                age = int(age_match.group(1))
                
                response = create_student(name, email, department, age)
                return jsonify({'response': response})
        
        elif 'count' in user_message or 'how many' in user_message:
            response = get_student_count()
            return jsonify({'response': response})
        
        elif 'find' in user_message and 'email' in user_message:
            email_match = re.search(r'email ([^\s]+)', user_message)
            if email_match:
                email = email_match.group(1).strip()
                response = get_student_by_email(email)
                return jsonify({'response': response})
        
        elif 'add' in user_message or 'new' in user_message:
            return jsonify({'response': 'To add a student, please provide: name, email, department, and age. Example: "Add a student named John Doe with email john@email.com, department Computer Science, age 20"'})
        
        return jsonify({'response': 'I can help you add students, count students, or find students by email. Please try one of the example commands.'})
        
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return jsonify({'error': str(e)}), 500