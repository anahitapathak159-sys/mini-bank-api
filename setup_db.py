import sqlite3

conn = sqlite3.connect("bank.db")   # opens the file, or creates it

conn.execute("DROP TABLE IF EXISTS accounts")   # start fresh each run
conn.execute("""
    CREATE TABLE accounts (
        id INTEGER PRIMARY KEY,
        owner TEXT,
        balance_cents INTEGER
    )
""")

conn.execute("INSERT INTO accounts (owner, balance_cents) VALUES ('Anahita', 10000)")
conn.execute("INSERT INTO accounts (owner, balance_cents) VALUES ('Dad', 50000)")

conn.commit()   # save the changes
conn.close()