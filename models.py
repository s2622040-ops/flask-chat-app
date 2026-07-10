from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):
    """ユーザーテーブル"""
# ユーザープロフィール
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(200), nullable=True)
    icon_file = db.Column(db.String(100), nullable=False, default='default.jpg') 
    hobby = db.Column(db.String(100))        
    school = db.Column(db.String(100))       
    location = db.Column(db.String(100))     
    role = db.Column(db.String(100))         
    oshi = db.Column(db.String(100))         
    comment = db.Column(db.String(200))      
    music = db.Column(db.String(100))        

    # ユーザーがログインしているかどうか
    @property
    def is_authenticated(self):
        return True

    @property
    def is_active(self):
        return True

    @property
    def is_anonymous(self):
        return False

    def get_id(self):
        return str(self.id)


class Room(db.Model):
    """チャット部屋テーブル"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)     # 部屋の名前
    theme = db.Column(db.String(100))                    # 部屋のテーマ
    password = db.Column(db.String(100))                 # パスワード（空なら招待制なし）
    limit_minutes = db.Column(db.Integer)                # 制限時間（分）
    comment = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, nullable=False)  # 作成された日時



class Message(db.Model):
    """チャットメッセージテーブル"""
    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, nullable=False)      # どの部屋のメッセージか
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)      # 誰が書いたメッセージか
    content = db.Column(db.Text, nullable=False)         # メッセージ本文
    created_at = db.Column(db.DateTime, nullable=False)  # 送信された日時
    user = db.relationship('User' , backref='message')
    
