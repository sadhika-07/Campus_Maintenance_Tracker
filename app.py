
from flask import Flask
from backend.routes.maintenance_routes import maintenance_bp

app = Flask(__name__)

app.register_blueprint(maintenance_bp)


@app.route("/")
def home():
    return {
        "message": "Campus Maintenance Tracker API is running"
    }


if __name__ == "__main__":
    app.run(debug=True)