from fastapi import FastAPI
from fastapi.responses import JSONResponse
from datetime import time, datetime
from requests import get

url = "https://catfact.ninja/fact"

app = FastAPI()

res = get(url=url)


@app.get("/")
def index():
    return JSONResponse({"status": "success"})

@app.get("/me")
def me():
    data = {
        "status":"success",
        "user": {
            "email": "jojothomas1515@gmail.com",
            "name": "Jojo Thomas",
            "stack": "php/railway"
        },
        "timestamp": datetime.now().isoformat(),
        "catfact": res.json().get("fact")
    }
    return JSONResponse(data)