from .db import Base, engine

def init_db():
    Base.metadata.create_all(bind=engine)

def anonymize_token(token: str) -> str:
    return token[:12] + '...' if token else ''
