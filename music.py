from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)
Music_FOLDER = os.path.join('static','music')

@app.route('/')
def index():
    files = [f for f in os.listdir(Music_FOLDER)if f.endswith('.mp4')]
    return render_template('index.html',files=files)

@app.route('/music/<filename>')
def serve_music(filename):
    return send_from_directory(Music_FOLDER,filename)

if __name__ == '__main__':
    app.run(debug=True)