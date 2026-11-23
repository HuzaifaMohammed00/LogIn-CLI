# Hardening a Python & PostgreSQL Login CLI (`secure_login.py`)

> **Author:** Huzaifa Mohammed (`Huz0x0`)  
> **Date:** 2026-11-23  
> **Category:** Secure Coding / Defense-in-Depth  
> **Environment:** Local Lab — Python (`psycopg2`, `bcrypt`, `python-dotenv`) + PostgreSQL 19.0

## 📌 Scenario

After exploiting `vulnerable_login.py` with `UNION`-based SQL Injection, I built `secure_login.py` from scratch to eliminate the vulnerability and apply proper authentication security controls. This write-up documents every defensive layer added and verifies that the previous exploit payloads no longer work.

## 🔍 Step-by-Step Hardening

### 1. Parameterized Queries (`psycopg2`)

Replaced Python f-strings with `%s` placeholders and a tuple of parameters so PostgreSQL treats user input strictly as data, never as SQL syntax.

```python
# Sign_up
cur.execute("insert into sec_users values (%s,%s)", (name, hashpw))

# log_in
cur.execute("select password from sec_users where name = %s", (name,))
```

> **Note:** Unlike SQLite (which uses `?`), `psycopg2` uses `%s` without surrounding single quotes (`' '`).

### 2. Password Hashing with `bcrypt`

Passwords are no longer stored in plaintext. On sign-up, `bcrypt` generates a unique random salt per user and hashes the password before storing it:

```python
hashpw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode()
```

On login, the app fetches only the stored hash for the given username and verifies it with `bcrypt.checkpw()`:

```python
stored_hash = row[0]
is_valid = bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8"))
```

### 3. Secrets Management with `.env` & `.gitignore`

Removed hardcoded database credentials from the source code. Connection settings (`DB_PASSWORD`, etc.) are stored in a local `.env` file, loaded via `python-dotenv`:

```python
load_dotenv()
password = os.getenv("DB_PASSWORD")
```

The `.env` file is listed inside `.gitignore` so secrets are never pushed to GitHub.

### 4. Database Isolation & Least Exposure

- Created a dedicated database (`sec_users`) and table (`sec_users`) with a `UNIQUE NOT NULL` constraint on `name` to prevent duplicate usernames and keep lab data separate from the vulnerable database.
- Removed unauthenticated table-dumping options and raw query row printing (`log in successful`, without printing `row`) so no database internals are exposed in the terminal.

## 🧪 Security Verification

Re-testing the exact `UNION`-based SQL Injection payload that previously dumped credentials from `vulnerable_login.py`:

```text
enter your name:' UNION SELECT name, password FROM sec_users LIMIT 1 OFFSET 0 --
enter your password:1
username or password wrong
```

**Result:** `psycopg2` treats the entire payload as a literal username string. No SQL syntax is executed, and no data is leaked.

## 💡 Key Takeaways

- **Parameterized queries stop SQLi at the root:** Treating input as bound parameters prevents quote-breaking and `UNION` injection completely.
- **`bcrypt` protects stored credentials:** Even if a database is ever leaked, salted `bcrypt` hashes resist fast brute-force cracking.
- **Never commit `.env`:** Keeping credentials in environment variables and excluding `.env` in `.gitignore` is mandatory before pushing any project to GitHub.
- **Defense in depth matters:** Combining parameterized queries, password hashing, `.env` secrets, and minimal terminal output closes multiple attack paths at once.
