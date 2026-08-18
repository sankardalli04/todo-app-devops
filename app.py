from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>DevOps Learning Project</h1>
    <p>Hello Sankar 🚀</p>
    <p>This app will be deployed using Docker and GitHub Actions.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004)