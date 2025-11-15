from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return "Hello, Docker World! And this is my feeling about this course. " \
            "feel like it is quite challenging for me to work with new  " \
            "people and new things."


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)