from fastapi import FastAPI

app = FastAPI(title='API da Karol e da Sofia')

@app.get("/")
def hello():
    return{"message": "Hello World!"}