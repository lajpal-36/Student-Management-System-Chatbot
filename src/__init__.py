from flask import Flask, send_from_directory, jsonify
import os
from dotenv import load_dotenv
from src.extensions import db
from src.models.student import Student
from src.routes.chatbot import chatbot_bp

load_dotenv()

def create_app():
    app = Flask(__name__, static_folder='static', static_url_path='')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.register_blueprint(chatbot_bp, url_prefix='/api')
    db.init_app(app)

    @app.route('/')
    def index():
        return send_from_directory('static', 'index.html')
    
    @app.route('/test-direct')
    def test_direct():
        return jsonify({'message': 'Flask is working'})

    with app.app_context():
        db.create_all()
    return app