from flask import Blueprint, render_template, request, redirect, url_for, flash,session
from flask_login import login_user, logout_user, login_required, current_user
from models import User, init_db

auth_bp = Blueprint('auth', __name__, template_folder='templates')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('farmer.farmer_chat'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if not username or not password:
            flash('Username and password are required.')
            return redirect(url_for('auth.register'))
        if User.get_by_username(username):
            flash('Username already exists.')
            return redirect(url_for('auth.register'))
        user = User(None, username, None)
        user.set_password(password)
        user.save()
        flash('Registration successful. Please log in.')
        return redirect(url_for('auth.login'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('farmer.farmer_chat'))
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.get_by_username(username)
        if user and user.check_password(password):
            login_user(user)
            # Clear any leftover chat session data from previous user
            session.pop('thread_id', None)
            session.pop('messages_history', None)
            session.pop('chat_threads', None)
            return redirect(url_for('farmer.farmer_chat'))
        flash('Invalid username or password.')
        return redirect(url_for('auth.login'))
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    # Clear chat-related session data to prevent mixing on next login
    session.pop('thread_id', None)
    session.pop('messages_history', None)
    session.pop('chat_threads', None)
    return redirect(url_for('index'))
