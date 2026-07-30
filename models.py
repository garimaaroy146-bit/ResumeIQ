from sqlalchemy.orm import Mapped,mapped_column
from database import Base

class QuerySession(Base):
    __tablename__='query_session'
    id:Mapped[int]=mapped_column(primary_key=True,autoincrement=True)
    user_query:Mapped[str]=mapped_column(nullable=False)
    llm_response:Mapped[str]=mapped_column(nullable=False)
    time_stamp:Mapped[str]=mapped_column(nullable=False)
