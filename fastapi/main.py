from fastapi import FastAPI, Request ,Form ,  HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from pymongo import MongoClient
from bson import ObjectId



app = FastAPI()  # <-- This is the `app` Uvicorn is looking for

# Mount static files only if directory exists
static_dir = Path("static")
if static_dir.exists() and static_dir.is_dir():
    app.mount("/static", StaticFiles(directory="static"), name="static")# Initialize templates

# for html templates    
templates = Jinja2Templates(directory="templates")

conn=MongoClient("mongodb+srv://shivshankarghantewar713_db_user:OzJoxzm8o6mxoRXl@learnfastapi.qev9lza.mongodb.net/")


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        request=request, name="about.html"
    )

@app.get("/getdata", response_class=HTMLResponse)
async def get_data(request: Request):
    docs=conn.mydb.notes.find()
    return templates.TemplateResponse(
        request=request, name="student.html", context={"docs": docs}
    )

@app.get("/", response_class=HTMLResponse)
async def getdata(request: Request):
    return templates.TemplateResponse(
        request=request, name="home.html"
    )

@app.get("/modify", response_class=HTMLResponse)
async def modify(request: Request):
    return templates.TemplateResponse(
        request=request, name="update.html"
    )


# Save form data
@app.post("/register")
def register(
    type: str = Form(...),
    name: str = Form(...)
):
    data = {
      "type":type,
      "name":name
    }

    conn.mydb.student.insert_one(data)

    return {"message": "Registration successful!"}



@app.get("/delete/{user_id}")
def delete_user(user_id):

    result = conn.mydb.student.delete_one({ "_id": ObjectId(user_id)})

    if result.deleted_count == 1:
        return {"message": "User deleted successfully"}

    return {"message": "User not found"}



@app.post("/update/{user_id}")
def update_user(
    user_id: str,
    type: str = Form(...),
    name: str = Form(...)
):

    if not ObjectId.is_valid(user_id):
        raise HTTPException(status_code=400, detail="Invalid ID")

    result = conn.mydb.student.update_one(
        {"_id": ObjectId(user_id)},
        {
            "$set": {
                "type": type,
                "name": name
            }
        }
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="User not found")

    return {"message": "User updated successfully"}
