from fastapi import FastAPI, HTTPException, Query
from typing import Annotated

def verify_api_token(token:Annotated[str, Query()] = "")-> None:
    if token != "nivel-intermedio-2026":
        raise HTTPException(
            status_code=403,
            detail="accedo denegado: token invalido"
        )
