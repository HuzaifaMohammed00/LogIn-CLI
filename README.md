# SQL Injection and Secure Authentication Lab

This Python and PostgreSQL learning project compares an intentionally vulnerable login example with a version that uses parameterized SQL queries and bcrypt password hashing. It is designed to demonstrate why unsafe query construction is dangerous and how common defensive controls improve an authentication flow.

> **Safety:** The vulnerable example is intentionally insecure. Run it only in a local, isolated lab with disposable data. Never expose it to a network or use it against real accounts or systems.

## Repository structure

- [`insecure_login/vulnerable_login.py`](insecure_login/vulnerable_login.py) — deliberately vulnerable demonstration.
- [`insecure_login/postgresql_union_sqli_cli_writeup.md`](insecure_login/postgresql_union_sqli_cli_writeup.md) — lab notes for the local demonstration.
- [`secure_login/secure_login.py`](secure_login/secure_login.py) — parameterized queries and bcrypt password hashing.
- [`secure_login/secure_login_writeup.md`](secure_login/secure_login_writeup.md) — implementation and defense notes.

## Requirements

- Python 3
- PostgreSQL
- Python packages: `psycopg2`, `bcrypt`, and `python-dotenv`

Install packages in a virtual environment:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install psycopg2 bcrypt python-dotenv
```

## Run the secure example

1. Create a PostgreSQL database and a table for the secure example:

   ```sql
   CREATE DATABASE sec_users;
   ```

   Connect to that database, then create the table:

   ```sql
   CREATE TABLE sec_users (
       name TEXT UNIQUE NOT NULL,
       password TEXT NOT NULL
   );
   ```

2. Create a `.env` file in the repository root with your local PostgreSQL connection settings:

   ```dotenv
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=sec_users
   DB_USER=your_database_user
   DB_PASSWORD=your_local_database_password
   ```

3. Start the secure demonstration:

   ```bash
   python secure_login/secure_login.py
   ```

Keep `.env` out of version control and use disposable credentials in this lab. The vulnerable script has different security properties by design; read its notes before running it and keep it isolated.

## Concepts demonstrated

- SQL parameters separate user data from query syntax.
- bcrypt hashes passwords before storage and verifies them during login.
- Secrets belong in local configuration, not source code.

This is an educational example, not a complete production authentication system.
