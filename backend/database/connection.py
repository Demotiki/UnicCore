import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username="uniccore",
    password=os.environ["POSTGRES_PASSWORD"],
    host="localhost",
    port=5432,
    database="uniccore",
)

engine = create_engine(DATABASE_URL)