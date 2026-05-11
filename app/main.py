from fastapi import FastAPI

app = FastAPI(title="test-scoring-service")


@app.get("/")
def hello() -> dict[str, str]:
    return {"message": "Hello from test-scoring-service"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
