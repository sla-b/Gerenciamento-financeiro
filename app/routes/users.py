from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from app.tables.users import User
from bcrypt import hashpw, gensalt
from app.utils.security import get_current_user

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

@router.patch('/me/password')
def update_password(new_password:str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    usuario = db.get(User, user.id)

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    usuario.senha_hash = hashpw(new_password.encode('utf-8'), gensalt()).decode('utf-8')
    db.commit()
    db.refresh(usuario)

    return {'message': 'A senha foi alterada com sucesso'}

@router.delete('/me')
def delete_user(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    usuario = db.get(User, user.id)

    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    db.delete(usuario)
    db.commit()

    return {'message': 'Usuário deletado com sucesso'}