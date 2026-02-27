from secrets import token_urlsafe

class Config(object):
    TESTING = True
    DEBUG = True
    DEVELOPMENT = True
    FLASK_ENV = 'development'
    SECRET_KEY = token_urlsafe(16)

    # MySQL (Homebrew) connection
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root@localhost/meal_app"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
