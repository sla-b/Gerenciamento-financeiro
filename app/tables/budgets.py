from sqlalchemy import Column, ForeignKey, Integer, Numeric, String

from database import Base


class Budgets(Base):
    __tablename__ = 'orcamento'

    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    limite = Column(Numeric(12, 2), nullable=False)
    user_id = Column(Integer, ForeignKey('usuario.id'), nullable=False)
    category_id = Column(Integer, ForeignKey('categorias.id'), nullable=False)