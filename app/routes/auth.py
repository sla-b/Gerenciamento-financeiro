from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import get_db, Base, engine
from app.schemas.usuario import Usuario, UsuarioCreate
from app.tables.users import User
from app.utils.security import hash_password, verify_password, create_access_token
from app.routes.auth import router as auth_router
from app.utils.security import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_router)


@app.post('/register', response_model=Usuario)
def post_user(dados: UsuarioCreate, db: Session = Depends(get_db)):
    novo_usuario = User(
        nome=dados.nome,
        email=dados.email,
        senha_hash=hash_password(dados.senha),
    )

    db.add(novo_usuario)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail='Esse email já está cadastrado')

    db.refresh(novo_usuario)
    return novo_usuario


@app.post('/login')
def post_login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    usuario_db = db.query(User).filter(User.email == form_data.username).first()

    if not usuario_db or not verify_password(form_data.password, usuario_db.senha_hash):
        raise HTTPException(status_code=401, detail='Email ou senha incorretos')

    token = create_access_token({'sub': str(usuario_db.id)})

    return {'access_token': token, 'token_type': 'bearer'}


@app.get('/me')
def get_me(user: Usuario = Depends(get_current_user)):
    
    return {
        "id": user.id,
        "nome": user.nome,
        "email": user.email,
    }