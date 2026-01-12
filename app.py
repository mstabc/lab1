from flask import Flask
import platform
import os

app = Flask(__name__)

@app.route("/")
def info():
    return {
        "python_version": platform.python_version(),
        "system": platform.system(),
        "hostname": os.uname().nodename
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
