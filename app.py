# app.py
from flask import Flask

from config import Config

app = Flask(__name__)
app.config.from_object(Config)
# --- Register routes AFTER app created ---
# This import must come after `app` is created to avoid circular imports.
from routes import *

if __name__ == "__main__":
    app.run(debug=True)
