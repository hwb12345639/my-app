from flask import Flask, render_template_string, request, jsonify, send_from_directory
import requests
import os
import re
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_IMAGE_SIZE = 2 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# -------------------------- 这里改成你自己的 --------------------------
WEBHOOK_URL = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=fead72ac-9774-445a-9c47-f0910d1da34a"
# ---------------------------------------------------------------------

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template_string('''
<h1>部署成功！</h1>
<p>你的项目已经正常运行了</p>
''')

@app.route('/submit', methods=['POST'])
def submit():
    return jsonify({"success": True, "msg": "测试成功"})

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# 给 Render 用的入口
application = app

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
