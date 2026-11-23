# SQL Injection Lab & Hardened Auth CLI (`LogIn-CLI`)

> **Author:** Huzaifa Mohammed (`Huz0x0`)  
> **Date:** 2026-11-23  
> **Stack:** Python (`psycopg2`, `bcrypt`, `python-dotenv`) · PostgreSQL 19.0  
> **Inspiration:** PortSwigger Web Security Academy (SQL Injection)

## 📌 Overview

To move beyond theory after practicing **PortSwigger Web Security Academy** SQL Injection labs, I built this project from scratch in Python and PostgreSQL to experience both sides of an authentication vulnerability:

1. **Break it (`vulnerable_login.py`):** Built an intentionally vulnerable CLI login app using Python f-strings (`select * from users where name='{name}'...`), then exploited it with `UNION`-based SQL Injection to bypass authentication and dump the database.
2. **Fix it (`secure_login.py`):** Rebuilt the app using parameterized queries (`%s`), `bcrypt` password hashing, environment variables (`.env`), and a dedicated `sec_users` database—then re-tested the same payloads to confirm the attack fails.

## 📂 Repository Structure

| File | Description |
| :--- | :--- |
| `vulnerable_login.py` | Intentionally vulnerable CLI app (f-string SQL queries, plaintext passwords) |
| `secure_login.py` | Hardened CLI app (`%s` parameterized queries, `bcrypt`, `.env`) |
| `postgresql_union_sqli_cli_writeup.md` | Full `UNION`-based SQL Injection exploitation walkthrough |
| `secure_login_writeup.md` | Hardening guide and defense verification for `secure_login.py` |
| `.gitignore` | Excludes `.env`, `.vscode/`, `__pycache__/`, and `.venv/` |

## ⚙️ Local Setup

1. **Install dependencies:**
   ```bash
   pip install psycopg2 bcrypt python-dotenv
   ```

2. **Create `.env` in the project root:**
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=sec_users
   DB_USER=postgres
   DB_PASSWORD=your_postgres_password
   ```

3. **Create the PostgreSQL database and table for `secure_login.py`:**
   ```sql
   CREATE DATABASE sec_users;
   \c sec_users
   CREATE TABLE sec_users (
       name TEXT UNIQUE NOT NULL,
       password TEXT NOT NULL
   );
   ```

4. **Run the hardened app:**
   ```bash
   python secure_login.py
   ```

## 💡 Key Takeaways

- **Building and breaking your own code** makes backend security flaws click immediately in a way reading alone cannot.
- **Parameterized queries (`%s`)** completely neutralize SQL Injection by separating SQL code from user-supplied data.
- **Security is layered:** Fixing SQLi is step one, but hashing passwords with `bcrypt`, hiding secrets in `.env`, and removing raw error/data output are just as critical.
