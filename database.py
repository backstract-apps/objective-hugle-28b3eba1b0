

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a137d99f12484c4a87c74d9c24fa1cf4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY1OTQxOTQsInAiOnsicm9hIjp7Im5zIjpbIjc4OGY2ODhjLTc5ODItNDg0OC05MzRmLWJlNTIxZDdhMWQ3MiJdfSwicnciOnsibnMiOlsiNzg4ZjY4OGMtNzk4Mi00ODQ4LTkzNGYtYmU1MjFkN2ExZDcyIl19fSwicmlkIjoiMjc1YTIzZGEtOTgxMC00YzFkLWI4M2ItMTFkMzQ4NzNmZjJiIn0.qXAl6tcgbWDIbgStwpffvGCnwSDiEEDISYv1sH0-7-35GapGuFdNbq_O9XNTymBpMLF2URvlk014REg0-mqKDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

