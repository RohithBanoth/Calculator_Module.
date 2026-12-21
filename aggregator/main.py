from fastapi import FastAPI,HTTPException
import requests
app=FastAPI(title="Calculator Aggregator Service")

@app.get("/calculate")
def calculate(a:int,b:int):
    params={"a":a,"b":b}
    try:
        addition=requests.get("http://127.0.0.1:8000/add",params=params,timeout=5)
        addition.raise_for_status()
        subtraction=requests.get("http://127.0.0.1:8001/subtract",params=params,timeout=5)
        subtraction.raise_for_status()
        multiplication=requests.get("http://127.0.0.1:8002/multiply",params=params,timeout=5)
        multiplication.raise_for_status()
        division=requests.get("http://127.0.0.1:8003/divide",params=params,timeout=5)
        if division.status_code==400:
            raise HTTPException(status_code=400,detail=division.json()["detail"])
        division.raise_for_status()
        percentage=requests.get("http://127.0.0.1:8004/percentage",params=params,timeout=5)
        percentage.raise_for_status()
        return {
            "addition":addition.json()["result"],
            "subtraction":subtraction.json()["result"],
            "multiplication":multiplication.json()["result"],
            "division":division.json()["result"],
            "percentage":percentage.json()["result"]
        }
    except requests.exceptions.Timeout:
        raise HTTPException(status_code=504,detail="Calculator service timed out")
    except requests.exceptions.ConnectionError:
        raise HTTPException(status_code=503,detail="Calculator service unavailable")
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=502,detail="Calculator service request failed")