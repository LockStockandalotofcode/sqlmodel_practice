from sqlmodel import create_engine
from models import sqlite_url

engine = create_engine(sqlite_url, echo=True)