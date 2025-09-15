from decouple import config
from dotenv import load_dotenv, dotenv_values
import os

load_dotenv()
class Config:
  SECRET_KEY= os.getenv('SECRET_KEY')
  SQLALCHEMY_TRACK_MODIFICATIONS= os.getenv('SQLALCHEMY_TRACK_MODIFICATIONS')

class DevConfig(Config):
  SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"
  DEBUG=True
  SQLALCHEMY_ECHO=True

class ProdConfig(Config):
  pass

class TestConfig(Config):
  SQLALCHEMY_DATABASE_URI='sqlite:///test.db'
  SQLALCHEMY_ECHO = False
  TESTING = True