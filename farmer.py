# farmer.py
from flask import Blueprint, render_template, redirect
from flask_login import login_required

farmer_bp = Blueprint("farmer", __name__, template_folder="templates")

@login_required
@farmer_bp.route("/farmer_chat", methods=["GET"])
def farmer_chat():
    # Static page: no dynamic logic, just render with empty data
    return render_template("farmer_chat.html",
                           messages=[],
                           threads=[],
                           current_thread=None)

@login_required
@farmer_bp.route("/switch_thread/<thread_id>")
def switch_thread(thread_id):
    # Static page: just redirect back to farmer_chat
    return redirect("/farmer_chat")

@login_required
@farmer_bp.route("/reset_chat")
def reset_chat():
    # Static page: just redirect back to farmer_chat
    return redirect("/farmer_chat")
