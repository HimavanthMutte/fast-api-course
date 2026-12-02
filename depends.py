from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


def secret_check(secret_key: str):
    if not secret_key:
        raise HTTPException(status_code=400, detail="Secret key is required")
    return "Verified"


@app.get("/orders")
def get_orders(secret_key_status: str = Depends(secret_check)):
    return {"items": ["Coffee", "Tea", "Juice"], "secret_key_status": secret_key_status}


@app.get("/users")
def get_users(secret_key_status: str = Depends(secret_check)):
    return {
        "users": ["Alice", "Bob", "Charlie"],
        "secret_key_status": secret_key_status,
    }


# This leads to duplication of logic instead we can use DEPENDS to avoid duplication of logic and make the code cleaner and more maintainable.
