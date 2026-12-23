from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"welcome"}

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
        "messege":"API running successfully"
    }
    