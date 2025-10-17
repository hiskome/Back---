from sqlalchemy import Column, Integer, String, DateTime
from .db_session import Base
import datetime


class Application(Base):
    __tablename__ = 'applications'

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    phone = Column(String(255))
    sport_type = Column(String(255))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    def __str__(self):
        return self.username

    def __repr__(self):
        return self.username
