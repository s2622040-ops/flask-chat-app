from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, current_user, login_required
from models import db, User, Room, Message
from utils.database import create_message, get_messages_by_room, get_all_rooms, get_room_by_id, update_user_profile
from utils.auth import register_user, login as auth_login, logout as auth_logout
from datetime import datetime
import os

# ===================================================
# アプリの初期化
# ===================================================
app = Flask(__name__)
app.config["SECRET_KEY"] = "your-secret-key-here"

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(
    BASE_DIR, "data", "app.db"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "auth_page"

# ===================================================
# Flask-Login のユーザー読み込み設定
# ===================================================
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ===================================================
# ルーティング（画面の道案内）
# ===================================================
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api")
def api_page():
    return render_template("api.html")

@app.route("/auth")
def auth_page():
    return render_template("auth.html")

# ===================================================
# ログイン・新規登録の処理
# ===================================================
@app.route("/register", methods=["POST"])
def register():
    username = request.form.get("username")
    password = request.form.get("password")
    user, error = register_user(username, password)
    
    if error:
        flash(error, "error")
        return redirect(url_for("auth_page"))
    else:
        # 成功した時は、自動ログインしてプロフィール画面へワープ
        auth_login(username, password)
        flash("登録が完了しました！プロフィールを作成しましょう！", "success")
        return redirect(url_for("profile_page"))

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    success, error = auth_login(username, password)
    
    if error:
        flash(error, "error")
        return redirect(url_for("auth_page"))
    else:
        # 成功した時は、チャットロビーへワープ
        flash("ログインしました！", "success")
        return redirect(url_for("chat_room_detail", room_id = 1))

@app.route("/logout")
def logout():
    auth_logout()
    flash("ログアウトしました！", "success")
    return redirect(url_for("auth_page"))

# ===================================================
# プロフィール画面の処理
# ===================================================
@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile_page():
    if request.method == "POST":
        name = request.form.get("name")
        hobby = request.form.get("hobby")
        school = request.form.get("school")
        location = request.form.get("location")
        role = request.form.get("role")
        oshi = request.form.get("oshi")
        comment = request.form.get("comment")
        music = request.form.get("music")

        update_user_profile(user_id=current_user.id, name=name, hobby=hobby, school=school, location=location , role=role, oshi=oshi, comment=comment, music=music)
        flash("プロフィールを保存しました！", "success")
        return redirect(url_for("chat_room_detail", room_id = 1))

    return render_template("profile.html")

# ===================================================
# 相手のプロフィール確認
# ===================================================
@app.route("/user/<int:user_id>")
@login_required
def view_profile(user_id):
    # クリックされた相手のIDから、データベースを検索
    user = User.query.get(user_id)
    
    if not user:
        flash("ユーザーが見つかりませんでした。", "error")
        return redirect(url_for("chat_rooms"))
        
    # 👇 ここが "view_profile.html" と "user=user" になっているか確認！
    return render_template("view_profile.html", user=user)
# ===================================================
# チャット機能の処理
# ===================================================
@app.route("/rooms", methods=["GET", "POST"])
@login_required
def chat_rooms():
    if request.method == "POST":
        room_name = request.form.get("room_name")
        room_theme = request.form.get("room_theme")
        password = request.form.get("password")
        limit_minutes = request.form.get("limit_minutes")
        room_comment = request.form.get("room_comment", "")

        new_room = Room(
            name=room_name,
            theme=room_theme,
            password=password,
            limit_minutes=int(limit_minutes) if limit_minutes else None,
            comment=room_comment,
            created_at=datetime.now()
        )
        db.session.add(new_room)
        db.session.commit()

        flash("新しい部屋を作成しました！", "success")
        return redirect(url_for("chat_room_detail", room_id=new_room.id))

    all_rooms = Room.query.all()
    return render_template("chat_room.html", rooms=None, all_rooms=all_rooms, messages=[])

# ===================================================
# ページ表示、メッセージ送信の受付
# ===================================================

@app.route("/room/<int:room_id>", methods=["GET", "POST"])
@login_required
def chat_room_detail(room_id):
    room = get_room_by_id(room_id)
    if not room:
        flash("指定されたチャット部屋が見つかりません。", "danger")
        return redirect(url_for("chat_rooms"))

    if request.method == "POST":
        message_content = request.form.get("content")
        if message_content:
            create_message(
                room_id=room.id,
                user_id=current_user.id,
                content=message_content
            )
            return redirect(url_for("chat_room_detail", room_id=room_id))

    messages = get_messages_by_room(room_id=room.id)
    all_rooms = get_all_rooms()
    return render_template("chat_room.html", room=room, messages=messages, all_rooms=all_rooms)

# ===================================================
# アンケート画面の処理
# ===================================================
@app.route("/survey", methods=["GET", "POST"])
def survey_page():
    if request.method == "POST":
        flash("アンケートありがとうございました！", "success")
        return redirect(url_for("index"))
        
    return render_template("survey.html")


# ===================================================
# アプリの起動 (絶対一番下)
# ===================================================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5001, debug=True)