from fastapi import FastAPI
app = FastAPI()

@app.get("/welcome")
def wecome():
    return {"message": "Welcome to ChatBot-RAG!"}
