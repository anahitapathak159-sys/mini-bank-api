import sqlite3
from pydantic import BaseModel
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

class Transfer(BaseModel):
    from_id: int
    to_id: int
    amount_cents: int

@app.post("/transfer")
def make_transfer(t: Transfer):
    conn = sqlite3.connect("bank.db")

    with conn:   # the transaction
        conn.execute(
            "UPDATE accounts SET balance_cents = balance_cents - ? WHERE id = ?",
            (t.amount_cents, t.from_id)
        )
        conn.execute(
            "UPDATE accounts SET balance_cents = balance_cents + ? WHERE id = ?",
            (t.amount_cents, t.to_id)
        )

    conn.close()
    return {"message": "Transfer complete"}