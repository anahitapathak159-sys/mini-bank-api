import sqlite3
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/balance/{account_id}")
def get_balance(account_id: int):
    conn = sqlite3.connect("bank.db")
    row = conn.execute(
        "SELECT owner, balance_cents FROM accounts WHERE id = ?",
        (account_id,)
    ).fetchone()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Account not found")

    return {"owner": row[0], "balance_cents": row[1]}