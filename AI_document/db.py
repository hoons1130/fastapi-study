from datetime import datetime
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column, Session
from sqlalchemy import String, create_engine, func, text
import os 
from dotenv import load_dotenv

load_dotenv()
Database = os.environ["Database"]
engine = create_engine(Database)

with engine.connect() as conn:
    result = conn.execute(text("SELECT 12212"))
    print(result.scalar_one())


class Base(DeclarativeBase):
    pass

class Summary(Base):
    __tablename__ = "summaries"
    id : Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(String(1000))
    summary: Mapped[str] = mapped_column(String(4000))
    content : Mapped[str] = mapped_column(String(4000))
    model : Mapped[str] = mapped_column(String(1000))
    created_at : Mapped[datetime] = mapped_column(server_default= func.current_timestamp())
