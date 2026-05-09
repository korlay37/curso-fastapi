from fastapi import FastAPI, Query
from typing import Annotated
from pydantic import AfterValidator

app = FastAPI()
# STRINGS
# max_length
# min_length
# pattern

# NUMBERS
# gt: greater than
# ge: greater than or equal
# lt: less than
# le: less than or equal

# METADATA
# title
# description
# alias
# deprecated

def check_valid_id(id: str):
    if id % 2 != 0:
        raise ValueError("Necesita ser par")
    return id

@app.get("/items/")
async def read_items(q: Annotated[
    int | None, 
    Query(
        gt=3, 
        title="Query",
        description="Lo que se va a buscar",
        alias="item-query",
        deprecated="True"
        )
    ] = None):
    results: dict = {"mensaje": "Acceso a get(read_items)"}
    if q:
        results.update({"q": q})
    return results