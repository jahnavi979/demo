from flask import Flask
import os

# Create Flask application
app = Flask(__name__)

# Route for homepage
@app.route('/')
def home():
    return "Hello World! Welcome to Flask."

# Run the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
