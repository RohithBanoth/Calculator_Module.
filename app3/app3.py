from fastapi import FastAPI
from rohith_calc import multiply
app=FastAPI()

@app.get("/multiply")
def multiplication(a:int,b:int):
    result=multiply(a,b)
    return {"result":result}