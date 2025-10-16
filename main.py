from fastapi import FastAPI, Query, Form, File, UploadFile, HTTPException
from typing import Union
from enum import Enum
from pydantic import BaseModel
from app.database import SessionLocal

db = SessionLocal()

app = FastAPI()

# Define a Pydantic model for request body
class Schema(BaseModel):
    name: str
    roll_no: int

# Enum for predefined choices
class choice_name(str,Enum):
    option1 = "DSA"
    option2 = "OOP"
    option3 = "Python"

@app.get('/hello')
async def root():
    return {"Hello": "World"}

@app.get('/items/{item_id}')
async def read_item(item_id):
    var_name = {"Path variable": item_id}
    return (var_name)

@app.get('/query')
async def query(name: Union[str, None] = None, roll_no: Union[str, None] = Query(default=None, min_length=1, max_length=4)):
    var_name = {f"Hello {name}, your roll number is {roll_no}"}
    return (var_name)

# Example: /model/DSA
@app.get('/model/{model_name}')
async def get_model(model_name: choice_name):
    if model_name == choice_name.option1:
        return {"model_name": model_name, "message": "You have selected Data Structures and Algorithms"}
    if model_name == choice_name.option2:
        return {"model_name": model_name, "message": "You have selected Object Oriented Programming"}
    if model_name == choice_name.option3:
        return {"model_name": model_name, "message": "You have selected Python Programming"}
    return {"model_name": model_name, "message": "Invalid Model Name"}

# json body
@app.post('/post_model')
async def post_model(schema: Schema):
    return {"message": "Model received", "data": schema}

# form data
@app.post('/form')
async def form_data(username: str = Form(...)):
    return {"message": f"Hello {username}, you have successfully submitted the form"}

# file upload and find length of file
@app.post('/file')
async def file_upload(file: bytes = File(...)):
    return {"message": "File uploaded successfully", "file_size": len(file)}

# multiple file upload
@app.post('/uploadfiles')
async def upload_files(file: UploadFile):
    return {"Files uploaded Successfully": True, "file_names": file.filename}

# multiple file upload with form data
@app.post('/upload/form/data')
async def form_data_with_files(file1: UploadFile , file2: UploadFile , name: str = Form(...)):
    return {"Files uploaded Successfully": True, "file_names": [file1.filename, file2.filename], "name": name}


items = {1, 2, 3}
# HTTP Exception Error Handling
@app.get('/HttpException')
async def httpexcetion(item:int):
    if item not in items:
        return {"message": "You have entered the correct item"}
    else:
        raise HTTPException(status_code=404, detail="Item not found")
