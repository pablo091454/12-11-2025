import os
DEFAULT_DSN = "mysql+pymysql://root:@localhost:3306/tienda_db?charset=utf8mb4"
class config:
    SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL",DEFAULT_DSN)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY= os.getenv("SECRET_KEY","secret")
    SQLALCHEMY_TRACK_MODIFICATIONS={"pool_pre_pring": True, "pool_recycle": 280}
    