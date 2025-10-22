from flask import Flask
from db import db
from routes import auth, food, delivery
from flask_cors import CORS
from routes.chat import bp as chat_bp

app = Flask(__name__)  # use double underscores

# --- CORS CONFIG ---
CORS(
    app,
    origins=[
        "http://localhost:3000",  # 👈 Local frontend
        "http://127.0.0.1:3000",  # 👈 Optional, both mean the same
    ],
    supports_credentials=True,
    allow_headers=["Content-Type", "Authorization"],
    methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
)


# --- SESSION CONFIG ---
app.config['SESSION_COOKIE_SAMESITE'] = 'None'
app.config['SESSION_COOKIE_SECURE'] = True

app.config.from_object('config.Config')
db.init_app(app)

# --- REGISTER BLUEPRINTS ---
app.register_blueprint(auth.bp, url_prefix='/api/auth')
app.register_blueprint(food.bp, url_prefix='/api/food')
app.register_blueprint(delivery.bp, url_prefix='/api/delivery')
app.register_blueprint(chat_bp, url_prefix='/api/chat')

@app.route('/')
def index():
    return {'message': 'Surplus2Serve Backend API'}

if __name__ == '__main__':  # use double underscores
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)

