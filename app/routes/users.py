from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.tables.users import User


router = APIRouter(prefix="/users", tags=["users"])

@router.patch("/{user_id}")
def update_user(user_id: int, user_data: dict, db: Session = Depends(get_db)):
    usuario = db.get(User, user_id)

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    for key, value in user_data.items():
        if hasattr(usuario, key):
            setattr(usuario, key, value)

    db.commit()
    db.refresh(usuario)

    return usuario

