from fastapi import FastAPI
from rohith_calc import add
app=FastAPI()

@app.get("/add")
def addition(a:int,b:int):
    result=add(a,b)
    return {"result":result}

import requests
@app.get("/calculate")
def calculate(a:int,b:int):
    response=requests.get(
        "http://127.0.0.1:8002/multiply",
        params={"a":a,"b":b},
        timeout=5
    )
    return response.json()