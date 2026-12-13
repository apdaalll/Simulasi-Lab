import os
from dotenv import load_dotenv

load_dotenv()

nama_app = os.getenv("APP_NAME")
debug = os.getenv("DEBUG")
database_host = os.getenv("DATABASE_HOST")
database_user = os.getenv("DATABASE_USER")
database_password = os.getenv("DATABASE_PASSWORD")

print(f"{nama_app}\n{debug}\n{database_host}\n{database_user}\n{database_password}")