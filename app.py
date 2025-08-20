import yt_dlp
from flask import Flask, render_template, request, send_file
import os
import uuid

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        url = request.form['url']
        unique_id = str(uuid.uuid4())[:8]
        output_filename = f'download/video_{unique_id}.mp4'  # 一致させる

        ydl_opts = {
            'format': 'bestvideo+bestaudio',
            'outtmpl': output_filename,
            'merge_output_format': 'mp4',
            'postprocessor_args': [
                '-c:v', 'copy',     # 映像はコピー
                '-c:a', 'aac',      # 音声はAACへ変換
                '-b:a', '192k'      # 音質指定
            ]
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            return send_file(output_filename, as_attachment=True)

        except Exception as e:
            return f"エラーが発生: {e}"

    # GET時はフォームを表示
    return render_template('youtube.html')

if __name__ == '__main__':
    app.run(debug=True)

    

