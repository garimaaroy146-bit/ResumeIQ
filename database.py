from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,create_session,DeclarativeBase

class Base(DeclarativeBase):
    pass

engine=create_engine('sqlite:///resume.db')
SessionLocal=sessionmaker(bind=engine)

session=SessionLocal()
Base.metadata.create_all(engine)
