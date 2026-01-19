from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Text, Boolean, Float, Date
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

from sqlalchemy.orm import relationship

from database.db import Base


# Создаем базовый класс для декларативных моделей


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    user_id = Column(BigInteger, unique=True)
    username = Column(Text)
    full_name = Column(Text)
    is_banned = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class Apartment(Base):
    __tablename__ = 'apartments'
    id = Column(Integer, primary_key=True)
    title = Column(Text)  # Название, краткое описани

    conveniences = Column(Text) #Удобства
    distance = Column(Text) #Дистанция до аэропорта, ЦАВа

    district = Column(Text)  # Район
    guests = Column(Integer)  # Кол-во гостей
    rooms = Column(Integer)  # Кол-во комнат
    price_per_day = Column(Float)  # Цена за сутки
    address = Column(Text)  # Адрес
    url_avito = Column(Text)
    url_realty = Column(Text)


class ApartmentPhotos(Base):
    __tablename__ = 'apartment_photos'
    id = Column(Integer, primary_key=True)
    apartment_id = Column(Integer)
    file_id = Column(Text)


class Utm(Base):
    __tablename__ = 'utms'
    id = Column(Integer, primary_key=True)
    statistics = Column(Integer, default=0)
    name = Column(Text)