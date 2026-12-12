from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

#variáveis para poder criar o banco de dados, como o engine, Base. _sessao_ faz comunicação com o banco de dados
DATABASE_URL = os.getenv('DATABASE_URL')
engine = create_engine(DATABASE_URL)
Base = declarative_base()
_sessao_ = sessionmaker(bind=engine)

#Conexão com o banco de dados
def get_db():
    db = _sessao_()
    try:
        yield db
    finally:
        db.close()