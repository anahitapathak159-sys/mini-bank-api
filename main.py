from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def say_hello():
        return {"message": "hi"}

@app.get("/balance")
def get_balance():
    return {"balance" : 100}
