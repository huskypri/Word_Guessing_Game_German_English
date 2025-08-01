import os
import sys
import webbrowser
from threading import Timer
from app import app

def open_browser():
    webbrowser.open('http://127.0.0.1:5000/')

if __name__ == '__main__':
    if getattr(sys, 'frozen', False):
        # If we're running as a bundled exe, we need to use sys._MEIPASS
        template_folder = os.path.join(sys._MEIPASS, 'templates')
        static_folder = os.path.join(sys._MEIPASS, 'static')
        app.template_folder = template_folder
        app.static_folder = static_folder
    
    # Open browser after a short delay
    Timer(1.5, open_browser).start()
    
    # Run the app
    app.run(port=5000)
