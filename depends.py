from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, Header, HTTPException, Request

app = FastAPI()


def token_check(request: Request):
    headers = request.headers
    authorization_headers = headers.get("Authorization")
    if not authorization_headers:
        raise HTTPException(status_code=401, detail="Authorization header missing")
    token = authorization_headers.split(" ")[1]
    payload = None
    try:
        payload = jwt.decode(token, "MY_SECRET_KEY", algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
    return payload


@app.get("/orders")
def get_orders(payload: Annotated[dict, Depends(token_check)]):
    return {"message": "Orders retrieved successfully", "user": payload}
