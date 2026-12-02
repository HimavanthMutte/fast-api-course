from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


@app.get("/orders")
def get_orders(secret_key: str):
    if not secret_key:
        raise HTTPException(status_code=400, detail="Secret key is required")
    return ["Coffee", "Tea", "Juice"]


@app.get("/users")
def get_users(secret_key: str):
    if not secret_key:
        raise HTTPException(status_code=400, detail="Secret key is required")
    return ["Alice", "Bob", "Charlie"]


# This leads to duplication of logic instead we can use DEPENDS to avoid duplication of logic and make the code cleaner and more maintainable.
