from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

@app.get("/blog")
def index(limit=10,  published:bool=True, sort:Optional[str]=None):
    # only get 10 published blogs
    if published:
        return {"data": f"{limit} published blog list from db"}
    else:
        return {"data": f"{limit} blog list from the db "}

@app.get("/blog/unpublished")
def unpublished():
    # fetch unpublished blogs
    return {"data": "unpublished blogs"}

@app.get("/blog/{id}")
def show(id: int):
    # fetch blog by id
    return {"data": id}

@app.get("/blog/{id}/comments")
def comments(id):
    # fetch comments for a blog by id
    return {"data": f"comments for blog {id}"}

class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None

@app.post("/blog")
def create_blog(blog: Blog):
    # create a blog
    return {"data": "blog is created"}