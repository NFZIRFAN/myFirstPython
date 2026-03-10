from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Hello, Python Develoffwfwfwfwper!</h1><p>This runs in your browser on port 8000!</p>"

if __name__ == "__main__":
    app.run(debug=True, port=8000)