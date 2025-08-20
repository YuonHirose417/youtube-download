from flask import Flask, render_template, request, send_file
from pytube import YouTube
import os
import tempfile

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form['url']
        try:
            yt = YouTube(url)
            stream = yt.streams.get_highest_resolution()

            # 一時フォルダにダウンロード
            temp_dir = tempfile.gettempdir()
            file_path = stream.download(output_path=temp_dir)

            return send_file(file_path, as_attachment=True)
        except Exception as e:
            return f"エラーが発生しました: {e}"

    return render_template('t.html')

if __name__ == '__main__':
    app.run(debug=True)
