import psycopg2
from psycopg2 import Error


def get_connection():
    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            dbname="users",
            user="postgres",
            password="YOUR_DB_PASSWORD",
        )
        return conn
    except Error as e:
        print(f"conn fail {e}")
        return None


def Sign_up(conn, name, password):
    try:
        with conn.cursor() as cur:
            cur.execute(f"insert into users values ('{name}','{password}')")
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
                f"select * from users where name='{name}' and password = '{password}'"
            )
            row = cur.fetchall()
            if row:
                print("log in successful", row)
                return True
            else:
                print("username or password wrong", row)
                return False

    except Error as r:
        conn.rollback()
        print("fail to save", r)
        return None


def retrive_data(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("select * from users")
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
    print("Welcome in insecure log in CLI project")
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
        else:
            print("invalid choice")


if __name__ == "__main__":
    connection = get_connection()
    if connection:
        main(connection)
        connection.close()
