import psycopg2
from psycopg2 import Error
import bcrypt
import os
from dotenv import load_dotenv

load_dotenv()
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
dbname = os.getenv("DB_NAME")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")


def get_connection():
    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            dbname=dbname,
            user=user,
            password=password,
        )
        return conn
    except Error as e:
        print(f"conn fail{e}")
        return None


def Sign_up(conn, name, password):
    hashpw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode()
    try:
        with conn.cursor() as cur:
            cur.execute("insert into sec_users values (%s,%s)", (name, hashpw))
            conn.commit()
            return True
    except Error as r:
        conn.rollback()
        print("fail to save")
        return None


def log_in(conn, name, password):
    try:
        with conn.cursor() as cur:
            cur.execute(
                "select password from sec_users where name= %s",
                (name,),
            )
            row = cur.fetchone()
            if row is None:
                print("username or password wrong")
                return False
            stored_hash = row[0]
            hashpw = bcrypt.checkpw(
                password.encode("utf-8"), stored_hash.encode("utf-8")
            )
            if hashpw:
                print("log in successful")
                return True
            else:
                print("username or password wrong")
                return False
    except Error as r:
        conn.rollback()
        print("fail to save", r)
        return None


def retrive_data(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("select * from sec_users")
            rows = cur.fetchall()
            for row in rows:
                print(row)

    except Error as e:
        conn.rollback()
        print("fail", e)
        return None


def get_info():
    name = input("enter your name:").strip()
    password = input("enter your password:").strip()
    return name, password


def main(conn):
    print("Welcome to Secure Login CLI Project")
    print("*" * 30)
    while True:
        print("""
    what do you want:
    1. Sign Up
    2. Log in 
            """)
        try:
            userchoice = int(input("").strip())
        except ValueError:
            print("invalid choice")
            return
        if userchoice == 1:
            name, password = get_info()
            if Sign_up(conn, name, password):
                print(f"the user {name} added seccssusfuly")
        elif userchoice == 2:
            name, password = get_info()
            log_in(conn, name, password)
        elif userchoice == 3:
            retrive_data(conn)
        else:
            print("invalid choice")


if __name__ == "__main__":
    connection = get_connection()
    if connection:
        main(connection)
        connection.close()
