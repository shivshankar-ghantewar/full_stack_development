from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="To-Do API")

# Allow the Vite development server to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "FastAPI Backend Connected Successfully!"}


@app.get("/tasks")
def get_tasks():
    return [
        {"id": 1, "title": "Learn React", "completed": True},
        {"id": 2, "title": "Learn FastAPI", "completed": True},
    ]
