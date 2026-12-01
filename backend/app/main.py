from fastapi import FastAPI

app = FastAPI(title="Splits API")

@app.get("/health")
def health():
    return {"status": "ok"}