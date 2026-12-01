"""Start the development server: python run.py"""
from app import create_app

app = create_app()

if __name__ == "__main__":
    # threaded=True lets several requests (e.g. Postman + browser) run at once
    app.run(host="127.0.0.1", port=5000, debug=False, threaded=True)
