from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sqlite3
import bcrypt

router = APIRouter()

# -----------------------------
# DATABASE
# -----------------------------
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")
conn.commit()

# -----------------------------
# SCHEMA
# -----------------------------
class User(BaseModel):
    username: str
    password: str

# -----------------------------
# HASH PASSWORD
# -----------------------------
def hash_password(password: str):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# -----------------------------
# VERIFY PASSWORD
# -----------------------------
def verify_password(password: str, hashed: bytes):
    return bcrypt.checkpw(password.encode('utf-8'), hashed)

# -----------------------------
# REGISTER
# -----------------------------
@router.post("/register")
def register(user: User):

    hashed_pw = hash_password(user.password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (user.username, hashed_pw)
        )
        conn.commit()
        return {"message": "User registered successfully"}

    except:
        raise HTTPException(status_code=400, detail="User already exists")

# -----------------------------
# LOGIN
# -----------------------------
@router.post("/login")
def login(user: User):

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (user.username,)
    )

    result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    stored_password = result[0]

    # SQLite stores as string → convert to bytes
    if isinstance(stored_password, str):
        stored_password = stored_password.encode('utf-8')

    if verify_password(user.password, stored_password):
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")