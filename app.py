from flask import Flask
from config import Config
from database import db
from routes.auth import auth_bp
from utils.security import bcrypt
from flask_jwt_extended import JWTManager

app = Flask(__name__)
app.config.from_object(Config)

# Init extensions
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Register routes
app.register_blueprint(auth_bp, url_prefix='/api')

# Create DB
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return {"message": "Flask Auth API Running"}

if __name__ == '__main__':
    app.run(debug=True)