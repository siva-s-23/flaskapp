from flask import Flask

application = Flask(__name__)

@application.route("/")
def home():
    return "Hello, Flask on AWS! 🚀"

if __name__ == "__main__":
    application.run(debug=True)
