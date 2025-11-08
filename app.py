# app.py
import os
from flask import Flask, render_template, request, redirect, session
from flask_login import LoginManager, current_user
from farmer import farmer_bp
from auth import auth_bp
from models import init_db
from dotenv import load_dotenv

load_dotenv()

def create_app():
    app = Flask(__name__, template_folder="templates")
    app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecretkey")  

    # Initialize database
    init_db()

    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(user_id):
        from models import User
        return User.get_by_id(int(user_id))

    # Register blueprints
    app.register_blueprint(farmer_bp)   # farmer routes: /farmer_chat, /switch_thread/<id>, /reset_chat
    app.register_blueprint(auth_bp)     # auth routes: /register, /login, /logout

    # Index route (landing page)
    @app.route("/", methods=["GET", "POST"])
    def index():
        if current_user.is_authenticated:
            return redirect("/farmer_chat")
        return render_template("index.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
