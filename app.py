from flask import Flask, redirect, request, render_template_string
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# --- CẤU HÌNH THÔNG TIN APP ---
APP_ID = os.getenv('APP_ID')
APP_SECRET = os.getenv('APP_SECRET')
REDIRECT_URI = os.getenv('REDIRECT_URI')
# ---------------------------------------------

@app.route('/')
def index():
    html = """
    <h2>Bài tập 5.9: Login with Facebook</h2>
    <a href="/login" style="padding: 10px 20px; background-color: #1877f2; color: white; text-decoration: none; border-radius: 5px; font-weight: bold;">
        Login with Facebook
    </a>
    """
    return html

@app.route('/login')
def login():
    # 1. Chuyển hướng người dùng sang Facebook để đăng nhập
    fb_login_url = f"https://www.facebook.com/v18.0/dialog/oauth?client_id={APP_ID}&redirect_uri={REDIRECT_URI}&scope=public_profile,email"
    return redirect(fb_login_url)

@app.route('/callback')
def callback():
    # 2. Facebook trả về một mã 'code' sau khi đăng nhập thành công
    code = request.args.get('code')
    if not code:
        return "Đăng nhập thất bại hoặc bị từ chối."

    # 3. Dùng 'code' để đổi lấy Access Token
    token_url = f"https://graph.facebook.com/v18.0/oauth/access_token?client_id={APP_ID}&redirect_uri={REDIRECT_URI}&client_secret={APP_SECRET}&code={code}"
    token_response = requests.get(token_url).json()
    access_token = token_response.get('access_token')

    if not access_token:
        return "Không lấy được access token."

    # 4. Gọi Graph API với Access Token
    graph_api_url = f"https://graph.facebook.com/me?fields=id,name,email,picture&access_token={access_token}"
    user_info = requests.get(graph_api_url).json()

    # 5. Hiển thị thông tin tên, email và ảnh đại diện
    result_html = """
    <h2>Đăng nhập thành công!</h2>
    <div style="border: 1px solid #ccc; padding: 20px; width: 300px; border-radius: 8px;">
        <img src="{{ user.picture.data.url }}" alt="Avatar" style="border-radius: 50%;"><br><br>
        <strong>Tên:</strong> {{ user.name }}<br>
        <strong>Email:</strong> {{ user.email }}
    </div>
    
    <h3>Dữ liệu JSON trả về từ API:</h3>
    <pre style="background: #f4f4f4; padding: 15px;">{{ user }}</pre>
    <br>
    <a href="/">Quay lại</a>
    """
    return render_template_string(result_html, user=user_info)

if __name__ == '__main__':
    app.run(debug=True, port=5000)