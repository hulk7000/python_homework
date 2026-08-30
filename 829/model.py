from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

Base = declarative_base()


class Password(Base):
    __tablename__ = "passwords"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    account = Column(
        String,
        unique=True,
        nullable=False
    )

    password = Column(
        String,
        nullable=False
    )

    created_time = Column(
        DateTime,
        default=datetime.now
    )