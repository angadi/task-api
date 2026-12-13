from fastapi import FastAPI

app = FastAPI()


@app.get("/", summary="Describe the API")
def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health", summary="Check the server is alive")
def health():
    return {"status": "ok"}
