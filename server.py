from flask import Flask

# Create Flask app
app = Flask(__name__)

# Create main route
@app.route("/")
def hello():
    return "Hello World"
