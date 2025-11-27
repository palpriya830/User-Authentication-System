import sqlite3
from UserAuthenticationSystem.schemas import UserCreate,UserLogin
from UserAuthenticationSystem.hashing import hash_password, varify_password


def db_connection():
    try:
        conn=sqlite3.connect("authentication.db")
        cursor=conn.cursor()
        return conn, cursor
    except Exception as e:
        print(f"failed to connect with db, error occurred is :{e}")
        return None,None

def create_table():
    conn,cursor=db_connection()
    cursor.execute("""create table if not exists users(
         id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
         )""")
    conn.commit()  # save changes
    conn.close() # closed the connection

def user_creation(data:UserCreate):
    conn,cursor=db_connection()
    hashed_pw = hash_password(data.password) # hashed password to insert into the db.
    cursor.execute("""insert into users(username,email,password) 
    values(?,?,?)"""
    ,(data.username, data.email, hashed_pw))
    conn.commit()
    conn.close()
    return {"message": "User created successfully"}

def user_login(data:UserLogin):
    conn, cursor = db_connection()
    cursor.execute("SELECT * FROM users WHERE email=?", (data.username,))
    user=cursor.fetchone() #fetchone() =?
    conn.close()
    if not user:
        return {"error": "Invalid email or password"}

    stored_password=user[3] # hashed password

    if not varify_password(data.password,stored_password): #verify both password if matched login,
        return {"error": "Invalid email or password"} # otherwise fail.
    return {"message": "Login successful"}




