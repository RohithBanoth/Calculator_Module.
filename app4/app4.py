from fastapi import FastAPI,HTTPException
from rohith_calc import divide
app=FastAPI()

@app.get("/divide")
def division(a:int,b:int):
    try:
        result=divide(a,b)
        return {"result":result}
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))