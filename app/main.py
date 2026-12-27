from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Welcome to Crypto Market Data Pipeline"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
