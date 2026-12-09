from flask import Flask  # Import Flask class

# Create a Flask application
app = Flask(__name__)

# Define the route for the homepage
@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

# Start the local web server
app.run()