from app import app  # noqa: F401
from routes import *  # noqa: F401

# This enables running the app directly with "python main.py"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
