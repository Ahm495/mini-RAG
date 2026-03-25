from fastapi import FastAPI
# from routes import routes

app = FastAPI()

@app.get("/welcome")
def welcome():
    return {
        "message": "Welcome to the FastAPI application!"
        
        } 