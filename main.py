from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

app.mount("/static", StaticFiles(directory="Static"), name="static")

@app.get("/")
def home():
    return FileResponse("Static/index.html")