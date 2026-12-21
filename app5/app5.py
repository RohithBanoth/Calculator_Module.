from fastapi import FastAPI
from rohith_calc import percentage
app=FastAPI()

@app.get("/percentage")
def calculate_percentage(a:float,b:float):
    result=percentage(a,b)
    return {"result":result}