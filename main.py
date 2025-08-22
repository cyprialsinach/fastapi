from fastapi import FastAPI

app = FastAPI()

@app.get("/blog")
def index():
    return {"data": "blog list"}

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