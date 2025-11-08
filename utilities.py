# utilities.py
import uuid
from flask import session

# ---------------- Session helpers ----------------
def generate_thread_id():
    return str(uuid.uuid4())

def add_thread(thread_id):
    if "chat_threads" not in session:
        session["chat_threads"] = []
    if thread_id not in session["chat_threads"]:
        session["chat_threads"].append(thread_id)
