from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Definimos a base para criar as tabelas
Base = declarative_base()

# Aqui definimos como a tabela do banco de dados deve ser (SQL)
class BookModel(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    titulo = Column(String)
    autor = Column(String)
    preco = Column(Float)
    isbn = Column(String)

# Criamos um banco de dados local (arquivo .db)
engine = create_engine('sqlite:///apex_quality.db')
Session = sessionmaker(bind=engine)

def init_db():
    # Aqui o SQLAlchemy cria as tabelas automaticamente
    Base.metadata.create_all(engine)