from fastapi import FastAPI

app = FastAPI(title = "Python Lab FastAPI",
              version="1.0.0")


@app.get("/")
async def root():
    return {"message": "Hello World"}