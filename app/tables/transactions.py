from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, Numeric, String, func

from database import Base


class Transactions(Base):
    __tablename__ = 'transacoes'

    id = Column(Integer, primary_key=True)
    descricao = Column(String(70))
    valor = Column(Numeric(12, 2), nullable=False)
    data = Column(Date, nullable=False)
    user_id = Column(Integer, ForeignKey('usuario.id'), nullable=False)
    category_id = Column(Integer, ForeignKey('categorias.id'), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
