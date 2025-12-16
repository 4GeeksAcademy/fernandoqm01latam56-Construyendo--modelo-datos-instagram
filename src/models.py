from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from eralchemy2 import render_er

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True)
    username = Column(String(60), unique=True, nullable=False)
    firstname = Column(String(60))
    lastname = Column(String(60))
    email = Column(String(120), unique=True, nullable=False)
    age = Column(String(60))

    posts = relationship("Post", back_populates="user")
    comments = relationship("Comment", back_populates="author")

    following = relationship(
        "Follower",
        foreign_keys="Follower.user_from_id",
        back_populates="follower"
    )
    followers = relationship(
        "Follower",
        foreign_keys="Follower.user_to_id",
        back_populates="followed"
    )


class Post(db.Model):
    __tablename__ = 'post'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('user.id'))

    user = relationship("User", back_populates="posts")
    media = relationship("Media", back_populates="post")
    comments = relationship("Comment", back_populates="post")



class Media(db.Model):
    __tablename__ = 'media'

    id = Column(Integer, primary_key=True)
    type = Column(String(20))  # image | video
    url = Column(String(300))
    post_id = Column(Integer, ForeignKey('post.id'))

    post = relationship("Post", back_populates="media")


class Comment(db.Model):
    __tablename__ = 'comment'

    id = Column(Integer, primary_key=True)
    comment_text = Column(Text)
    author_id = Column(Integer, ForeignKey('user.id'))
    post_id = Column(Integer, ForeignKey('post.id'))

    author = relationship("User", back_populates="comments")
    post = relationship("Post", back_populates="comments")


class Follower(db.Model):
    __tablename__ = 'follower'

    id = Column(Integer, primary_key=True)
    user_from_id = Column(Integer, ForeignKey('user.id'))
    user_to_id = Column(Integer, ForeignKey('user.id'))

    follower = relationship(
        "User",
        foreign_keys=[user_from_id],
        back_populates="following"
    )
    followed = relationship(
        "User",
        foreign_keys=[user_to_id],
        back_populates="followers"
    )

try:
    render_er(db.Model, 'diagram.png')
    print("Diagrama generado correctamente")
except Exception as e:
    print(e)
