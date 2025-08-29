from flask import Flask
# Create a Flask application instance
app = Flask(__name__)

# Define a route for the root URL
@app.route("/")
def hello():
    return "Hello, World from Flask in Docker!"

# Run the application on port 5000
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
