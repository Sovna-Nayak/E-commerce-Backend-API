from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from auth import schemas, models, utils
from db import get_db
from fastapi.security import OAuth2PasswordRequestForm, HTTPBearer, HTTPAuthorizationCredentials
router = APIRouter(prefix="/auth", tags=["Auth"])

# ---------------- Auth Helpers ----------------
security = HTTPBearer()


@router.post("/signup", response_model=schemas.UserOut, status_code=201)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.username == user.username).first():
         raise HTTPException(status_code=400, detail="Username already exists")
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already in use")


    new_user = models.User(
    username=user.username,
    email=user.email,
    hashed_password=utils.hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not utils.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token_data = {"sub": user.username, "email": user.email}
    access_token = utils.create_access_token(token_data)
    return {"access_token": access_token, "token_type": "bearer"}

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
    ):
    token = credentials.credentials
    payload = utils.decode_access_token(token)
    username: str = payload.get("sub")
    if username is None:
       raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    user = db.query(models.User).filter(models.User.username == username).first()
    if user is None:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user




@router.get("/me", response_model=schemas.UserOut)
def read_me(current_user = Depends(get_current_user)):
   return current_user




















# def create_access_token(data: dict, expires_minutes: int = 60):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET, algorithm=ALGORITHM)


# def decode_access_token(token: str):
#     try:
#         payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
#         return payload
#     except jwt.ExpiredSignatureError:
#         raise HTTPException(status_code=401, detail="Token expired")
#     except jwt.InvalidTokenError:
#         raise HTTPException(status_code=401, detail="Invalid token")


# def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(security),
#     db: Session = Depends(get_db)
# ):
#     """
#     Expects header: Authorization: Bearer <token>
#     """
#     token = credentials.credentials
#     try:
#         payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM])
#         username: str = payload.get("sub")
#         if username is None:
#             raise HTTPException(status_code=401, detail="Invalid token")
#     except jwt.ExpiredSignatureError:
#         raise HTTPException(status_code=401, detail="Token expired")
#     except jwt.InvalidTokenError:
#         raise HTTPException(status_code=401, detail="Invalid token")
    
#     user = db.query(models.User).filter(models.User.username == username).first()
#     if user is None:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user
#     if user is None:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user


# # ------------------ Routes ------------------

# @router.post('/signup', response_model=schemas.UserOut)
# def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
#     if db.query(models.User).filter(models.User.username == user.username).first():
#         raise HTTPException(status_code=400, detail='Username already exists')
#     if db.query(models.User).filter(models.User.email == user.email).first():
#         raise HTTPException(status_code=400, detail='Email already in use')
    
#     new_user = models.User(
#         username=user.username,
#         email=user.email,
#         hashed_password=utils.hash_password(user.password)
#     )
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @router.post('/login', response_model=schemas.Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.username == form_data.username).first()
#     if not user or not utils.verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=401, detail='Invalid credentials')

#     access_token = create_access_token({"sub": user.username, "email": user.email})
#     return {"access_token": access_token, "token_type": "bearer"}

# @router.get("/me")
# def read_me(current_user = Depends(get_current_user)):
#     return {"username": current_user.username, "email": current_user.email}


# models.Base.metadata.create_all(bind=engine)
# router = APIRouter()

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.post("/signup", response_model=schemas.Token)
# def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
#     db_user = db.query(models.User).filter(models.User.email == user.email).first()
#     if db_user:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     hashed_pw = utils.hash_password(user.password)
#     new_user = models.User(email=user.email, hashed_password=hashed_pw)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     token = utils.create_access_token({"sub": new_user.email})
#     return {"access_token": token}

# @router.post("/login", response_model=schemas.Token)
# def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.email == form_data.username).first()
#     if not user or not utils.verify_password(form_data.password, user.hashed_password):
#         raise HTTPException(status_code=401, detail="Invalid credentials")
#     token = utils.create_access_token({"sub": user.email})
#     return {"access_token": token}

# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
#     from jose import JWTError, jwt
#     from auth.utils import SECRET_KEY, ALGORITHM
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email: str = payload.get("sub")
#         if email is None:
#             raise HTTPException(status_code=401, detail="Invalid token")
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")
#     user = db.query(models.User).filter(models.User.email == email).first()
#     if user is None:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user



# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from auth import schemas, models, utils
# from products.db import SessionLocal, engine
# from fastapi.security import OAuth2PasswordBearer
# from jose import JWTError, jwt
# from auth.utils import SECRET_KEY, ALGORITHM


# models.Base.metadata.create_all(bind=engine)
# router = APIRouter()

# # Users provide token in Authorization header
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.post("/signup", response_model=schemas.Token)
# def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
#     db_user = db.query(models.User).filter(models.User.email == user.email).first()
#     if db_user:
#         raise HTTPException(status_code=400, detail="Email already registered")
#     hashed_pw = utils.hash_password(user.password)
#     new_user = models.User(email=user.email, hashed_password=hashed_pw)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     token = utils.create_access_token({"sub": new_user.email})
#     return {"access_token": token}

# @router.post("/login", response_model=schemas.Token)
# def login(user_email: schemas.UserLogin, db: Session = Depends(get_db)):
#     """
#     Login using only email and token creation. No password needed.
#     """
#     user = db.query(models.User).filter(models.User.email == user_email.email).first()
#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")
#     token = utils.create_access_token({"sub": user.email})
#     return {"access_token": token}

# def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
#     """
#     Token-only authorization. Verifies the token and returns the user.
#     """

#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         email: str = payload.get("sub")
#         if email is None:
#             raise HTTPException(status_code=401, detail="Invalid token")
#     except JWTError:
#         raise HTTPException(status_code=401, detail="Invalid token")

#     user = db.query(models.User).filter(models.User.email == email).first()
#     if user is None:
#         raise HTTPException(status_code=404, detail="User not found")
#     return user
