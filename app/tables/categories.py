from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, func
from database import Base


class Categories(Base):
    __tablename__ = 'categorias'

    id = Column(Integer, primary_key=True)
    nome = Column(String(70), nullable=False)
    tipo = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey('usuario.id'), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )