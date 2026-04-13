

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cf4b638092394fe9ab2abeced8cd0a4a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYwNjE5MDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4NTg5LWUwMDEtNzkyYS05OTFiLTM2NDRmZGIxOTBiZCJdfSwicnciOnsibnMiOlsiMDE5ZDg1ODktZTAwMS03OTJhLTk5MWItMzY0NGZkYjE5MGJkIl19fSwicmlkIjoiNTFkNGIwNjItZWZhYi00Y2I1LWI5OGYtY2IxZmYyMWZiYjBmIn0.SdD1bahb_nWGA0Nw5z5Ydy2Nw9wV3M7ToqQURSnCanBofzjiYW_wN-dk-mIOK_sS56TVHlj7zbttcq5jWD5nBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

