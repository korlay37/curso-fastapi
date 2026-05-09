# OAuth 2 flujo de password + Bearer token
# Frontend(username+password) -> /token -> retorna token

from fastapi import Depends, FastAPI
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="token")

@app.get("/items/")
async def get_items(token: Annotated[str, Depends(oauth2_scheme)]):
    return {"token": token}