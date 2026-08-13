from fastapi import FastAPI

app = FastAPI(title="Assistente de Marketing IA")


@app.get("/health")
def health():
    return {"status": "ok"}
