from fastapi import FastAPI
from rohith_calc import subtract
app=FastAPI()

@app.get("/subtract")
def subtraction(a:int,b:int):
    result=subtract(a,b)
    return {"result":result}