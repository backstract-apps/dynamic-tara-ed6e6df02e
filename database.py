

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-be7dca5ffa13485db0de677fb7fa3298-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg1ODY2OTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUxYzA3LTJmMDEtNzc3Yy05YmJjLTg4MDUzYjIyZDUzOSJdfSwicnciOnsibnMiOlsiMDE5ZTFjMDctMmYwMS03NzdjLTliYmMtODgwNTNiMjJkNTM5Il19fSwicmlkIjoiY2ZmMmVmNzAtYTQ0Ny00MDczLWExMzMtZjdmNGU2Y2FkMTY1In0.d0Wz7FnuowY_0Nf44SF6r7PBAccgVq7JDeE7k9SEtbRtTEnjKkRk2ygPGDtdzexu9UTC_Jyjsu97JCVKNJK9AQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

