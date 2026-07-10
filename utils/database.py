from models import db, Message,Room
from datetime import datetime

# ===================================================
# チャットメッセージの操作
# ===================================================

def get_messages_by_room(room_id):
    """特定の部屋のメッセージを古い順にすべて取得する"""
    return Message.query.filter_by(room_id=room_id).order_by(Message.created_at.asc()).all()


def create_message(room_id, user_id, content):
    """新しいチャットメッセージを保存する"""
    message = Message(
        room_id=room_id,
        user_id=user_id,
        content=content,
        created_at = datetime.now()
    )
    db.session.add(message)
    db.session.commit()
    return message


# ===================================================
# チャット部屋の操作
# ===================================================

def get_all_rooms():
    """すべてのチャット部屋を取得する"""
    return Room.query.all()


def get_room_by_id(room_id):
    """IDで特定の部屋の情報を取得する"""
    return Room.query.get(room_id)

# ===================================================
# プロフィールの操作
# ===================================================



def update_user_profile(user_id, name, hobby, school, location, role, oshi, comment, music):
    """ユーザーのプロフィール情報を更新する"""
    from models import User 
    user = User.query.get(user_id)
    if user:
        user.name = name
        user.hobby = hobby
        user.school = school
        user.location = location
        user.role = role
        user.oshi = oshi
        user.comment = comment
        user.music = music
        db.session.commit()
        return user
    return None

def create_profile(user_id, hobby, school, location , role ,oshi , comment, music):
    """新しくプロフィールデータを登録する"""
    from models import Profile
    new_profile = Profile(
        user_id=user_id,
        hobby=hobby,
        school=school,
        location=location,
        role = role,
        oshi = oshi,
        comment = comment,
        music = music
        )
    db.session.add(new_profile)
    db.session.commit()
    return new_profile