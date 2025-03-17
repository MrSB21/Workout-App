from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def root():
    return "yay auth is running"