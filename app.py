from datetime import datetime
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello, World!<br>Current date and time: {now}"
