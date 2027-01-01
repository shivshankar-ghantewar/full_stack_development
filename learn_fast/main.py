from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from pymongo import MongoClient


app = FastAPI()  # <-- This is the `app` Uvicorn is looking for

# Mount static files only if directory exists
static_dir = Path("static")
if static_dir.exists() and static_dir.is_dir():
    app.mount("/static", StaticFiles(directory="static"), name="static")# Initialize templates

# for html templates    
templates = Jinja2Templates(directory="templates")

@app.get("/")
def read_root():
    return {"Hello": "World"}

conn=MongoClient("mongodb+srv://shivshankarghantewar713_db_user:OzJoxzm8o6mxoRXl@learnfastapi.qev9lza.mongodb.net/")


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        request=request, name="about.html"
    )

@app.get("/getdata", response_class=HTMLResponse)
async def getdata(request: Request):
    docs=conn.mydb.student.find_one()
    return templates.TemplateResponse(
        request=request, name="student.html", context={"docs": docs}
    )
