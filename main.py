from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello from Railway! 🚂", "status": "operational"}

@app.get("/health")
def health():
    return {"healthy": True}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
