from flask import Flask
from flask_cors import CORS
from api.routes import api

app = Flask(__name__)
CORS(app)

app.register_blueprint(api, url_prefix="/api")

@app.route("/")
def home():
    return {"message": "Social Media Post Generator API is running"}

if __name__ == "__main__":
    app.run(debug=True)

@app.route("/health")
def health():
    return {"status": "backend_ok"}
