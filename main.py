from fastapi import FastAPI

app = FastAPI(title="My Python Application")


@app.get("/")
async def home() -> dict[str, str]:
    return {
        "message": "Hello from Python!",
        "status": "running"
    }


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy"}
