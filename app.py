from src import create_app
import os

app = create_app()

@app.route('/test')
def test():
    return 'Flask is working!'

if __name__ == '__main__':
    debug_mode = os.getenv('APP_DEBUG', False).upper() == 'TRUE'
    port = os.getenv('APP_PORT', 5000)
    print(f"Starting Flask on port {port}")
    app.run(debug=debug_mode, port=port, host='0.0.0.0')