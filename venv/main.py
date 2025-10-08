from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Massage": "Welcom to Resume Intelligent API "}

@app.get("/health")
def check_health():
    return {"Status":"ok","Service":"Fast API runing successfully"}