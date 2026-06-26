"""Convenience launcher for the FAQ Chatbot project.

Run this file from the parent folder with:
    py app.py

The actual Flask project lives inside the FAQ_Chatbot folder.
"""

import os
import runpy


PROJECT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FAQ_Chatbot")
APP_FILE = os.path.join(PROJECT_DIR, "app.py")

os.chdir(PROJECT_DIR)
runpy.run_path(APP_FILE, run_name="__main__")
